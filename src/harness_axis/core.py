from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from typing import Any

SCHEMA = "harness-axis-run-v0.1"
TEXT_EXT = {".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".py", ".js", ".ts", ".sh", ".html", ".css", ".svg", ".xml"}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".cache", "dist", "build"}
CONTROL_NAMES = {"claude.md", "agents.md", "skill.md", "settings.json", "mcp.json", "hooks.json", "roadmap.md"}
PATH_RE = re.compile(r"(?<![\w.-])(?:\./|\.\./)?[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+")
ROUTE_ROOTS = {".claude", ".agents", ".github", "hooks", "skills", "agents", "commands", "docs", "scripts", "src", "config", "settings", "automation"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n"


def atomic_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def under(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def target_path_id(target: Path) -> str:
    return digest(str(target.expanduser().resolve()).encode())


def validate_output_boundary(run_dir: Path, target: Path, output: Path) -> tuple[Path, Path]:
    run_dir = run_dir.expanduser().resolve(); target = target.expanduser().resolve()
    run = json.loads((run_dir / "RUN.json").read_text())
    if run.get("target_path_id") != target_path_id(target): raise ValueError("provided target does not match the frozen run")
    requested = output.expanduser().absolute()
    if os.path.lexists(requested): raise ValueError("output must not already exist")
    if requested.parent.is_symlink(): raise ValueError("output parent must not be a symlink")
    resolved = requested.resolve(strict=False)
    if under(resolved, run_dir): raise ValueError("output must be outside the frozen run")
    if under(resolved, target): raise ValueError("output must be outside the reviewed target")
    return target, resolved


def zone(rel: str) -> str:
    parts = {p.lower() for p in Path(rel).parts}
    name = Path(rel).name.lower()
    if parts & {"node_modules", ".venv", "venv", "vendor"}: return "dependency"
    if parts & {"archive", "archives", "backup", "backups"}: return "archive"
    if parts & {"generated", "dist", "build", "cache", ".cache", "examples", "fixtures", "tests"}: return "generated"
    if name in CONTROL_NAMES or parts & {".claude", ".agents", "skills", "agents", "hooks", "commands"}: return "control"
    if parts & {"logs", "evidence", "receipts", "state"}: return "state-evidence"
    return "corpus"


def snapshot_id(records: list[dict[str, Any]]) -> str:
    stable = [{"path": r["path"], "sha256": r["sha256"], "size": r["size"]} for r in records]
    return digest(canonical(stable).encode())


def scan(target: Path, max_files: int, max_bytes: int) -> dict[str, Any]:
    target = target.expanduser().resolve()
    records: list[dict[str, Any]] = []
    observations: list[dict[str, Any]] = []
    inaccessible: list[str] = []
    symlinks: list[str] = []
    content_skipped: list[str] = []
    excluded_directories: list[str] = []
    total_bytes = 0
    discovered = 0
    limited = False
    hashes: dict[str, list[str]] = {}

    def walk_error(exc: OSError) -> None:
        raw = Path(exc.filename) if exc.filename else target
        try: inaccessible.append(raw.resolve().relative_to(target).as_posix())
        except ValueError: inaccessible.append("<outside-or-unresolved>")

    for root, dirs, files in os.walk(target, followlinks=False, onerror=walk_error):
        rootp = Path(root)
        kept = []
        for d in sorted(dirs):
            p = rootp / d
            rel = p.relative_to(target).as_posix()
            if p.is_symlink():
                discovered += 1
                if len(records) >= max_files:
                    limited = True; continue
                link = os.readlink(p)
                symlinks.append(rel)
                records.append({"path": rel, "size": len(link.encode()), "sha256": digest(link.encode()), "hash_mode": "symlink-target", "zone": zone(rel), "text_inspected": False, "kind": "symlink"})
                continue
            if d in SKIP_DIRS:
                excluded_directories.append(rel)
                continue
            kept.append(d)
        dirs[:] = kept
        for name in sorted(files):
            discovered += 1
            if len(records) >= max_files:
                limited = True; continue
            path = rootp / name
            rel = path.relative_to(target).as_posix()
            if path.is_symlink():
                link = os.readlink(path)
                symlinks.append(rel)
                records.append({"path": rel, "size": len(link.encode()), "sha256": digest(link.encode()), "hash_mode": "symlink-target", "zone": zone(rel), "text_inspected": False, "kind": "symlink"})
                continue
            try:
                stat = path.stat()
                size = stat.st_size
                inspect_text = path.suffix.lower() in TEXT_EXT and size <= 5_000_000 and total_bytes + size <= max_bytes
                if inspect_text:
                    data = path.read_bytes()
                    sha = digest(data)
                    hash_mode = "content"
                else:
                    data = None
                    sha = digest(f"{size}:{stat.st_mtime_ns}".encode())
                    hash_mode = "metadata-size-mtime"
                    if path.suffix.lower() in TEXT_EXT:
                        content_skipped.append(rel)
            except (OSError, PermissionError):
                inaccessible.append(rel); continue
            item = {"path": rel, "size": size, "sha256": sha, "hash_mode": hash_mode, "zone": zone(rel), "text_inspected": False, "kind": "file"}
            hashes.setdefault(sha, []).append(rel)
            if data is not None:
                text = data.decode("utf-8", errors="replace")
                total_bytes += size
                item["text_inspected"] = True
                reference_exts = {".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".ini", ".cfg"}
                refs = sorted(set(m.group(0).rstrip(".,:;)\"]'") for m in PATH_RE.finditer(text)))[:100] if item["zone"] in {"control", "corpus"} and path.suffix.lower() in reference_exts else []
                for ref in refs:
                    first = Path(ref).parts[0]
                    if not (first in ROUTE_ROOTS or (target / first).exists()):
                        continue
                    local_candidate = (path.parent / ref).resolve()
                    root_candidate = (target / ref).resolve()
                    rel_parts = path.relative_to(target).parts
                    lower_parts = [part.lower() for part in rel_parts]
                    in_skill = "skills" in lower_parts
                    skill_candidate = None
                    if in_skill:
                        skill_index = lower_parts.index("skills")
                        if len(rel_parts) > skill_index + 1:
                            skill_root = target.joinpath(*rel_parts[:skill_index + 2])
                            skill_candidate = (skill_root / ref).resolve()
                    if ref.startswith(("./", "../")) or local_candidate.exists():
                        candidate = local_candidate
                    elif skill_candidate is not None and (skill_candidate.exists() or first in {"scripts", "assets", "references"}):
                        candidate = skill_candidate
                    else:
                        candidate = root_candidate
                    if under(candidate, target):
                        observations.append({"type": "reference", "source": rel, "target": candidate.relative_to(target).as_posix(), "exists": candidate.exists(), "evidence": "static-text"})
            records.append(item)
            if item["zone"] == "control":
                observations.append({"type": "control", "path": rel, "kind": path.name.lower(), "evidence": "presence-only"})

    duplicates = [{"sha256": h, "paths": ps} for h, ps in hashes.items() if len(ps) > 1]
    authorities = [r["path"] for r in records if Path(r["path"]).name.lower() in {"claude.md", "agents.md", "settings.json"}]
    missing = [o for o in observations if o["type"] == "reference" and not o["exists"]]
    coverage = {
        "status": "PARTIAL" if limited or inaccessible or content_skipped or excluded_directories else "COMPLETE",
        "files_discovered": discovered,
        "files_observed": len(records),
        "bytes_inspected_as_text": total_bytes,
        "binary_content_read": False,
        "max_files": max_files,
        "max_bytes": max_bytes,
        "inaccessible": inaccessible,
        "content_skipped": sorted(set(content_skipped)),
        "excluded_directories": sorted(set(excluded_directories)),
        "symlinks_not_followed": symlinks,
        "limit_reached": limited,
        "zones": {z: sum(1 for r in records if r["zone"] == z) for z in sorted({r["zone"] for r in records})},
    }
    findings = []
    if len(authorities) > 1:
        findings.append({"id": "AUTHORITY-CANDIDATES", "severity": "review", "summary": f"{len(authorities)} authority candidates require precedence review", "evidence": authorities})
    for d in duplicates[:20]:
        findings.append({"id": "DUPLICATE-BYTES", "severity": "review", "summary": "Byte-identical files may be generated copies or competing sources", "evidence": d["paths"]})
    for m in missing[:30]:
        findings.append({"id": "MISSING-REFERENCE", "severity": "warning", "summary": f"Static reference does not resolve: {m['target']}", "evidence": [m["source"]]})
    return {"artifacts": records, "observations": observations, "coverage": coverage, "duplicates": duplicates, "authorities": authorities, "findings": findings, "snapshot_id": snapshot_id(records)}


def static_score(scan_result: dict[str, Any]) -> dict[str, Any]:
    findings = scan_result["findings"]
    raw = 100
    raw -= min(20, sum(f["id"] == "AUTHORITY-CANDIDATES" for f in findings) * 15)
    raw -= min(25, sum(f["id"] == "MISSING-REFERENCE" for f in findings) * 5)
    raw -= min(15, sum(f["id"] == "DUPLICATE-BYTES" for f in findings) * 2)
    if scan_result["coverage"]["status"] == "PARTIAL": raw -= 20
    raw = max(0, raw)
    return {
        "standard": "HARNESS-100-STATIC-ALPHA",
        "mode": "STATIC_ONLY_NOT_PROTOCOL_COMPLIANT",
        "raw_signal": raw,
        "evidence_cap": 40,
        "score": min(raw, 40),
        "maturity_band": None,
        "ranking_eligible": False,
        "snapshot_id": scan_result["snapshot_id"],
        "explanation": "Static presence and textual references cannot prove activation, success, safety, or runtime health. The score is capped at 40.",
    }


def render_atlas(run: dict[str, Any], coverage: dict[str, Any], score: dict[str, Any], findings: list[dict[str, Any]]) -> str:
    cards = "".join(f"<article><b>{escape(f['id'])}</b><p>{escape(f['summary'])}</p><small>{escape(', '.join(f['evidence'][:8]))}</small></article>" for f in findings) or "<article><b>No bounded findings</b><p>This does not prove the harness is healthy.</p></article>"
    zones = "".join(f"<li>{escape(str(k))}: {escape(str(v))}</li>" for k,v in coverage.get("zones",{}).items())
    return f"""<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>Harness Axis report</title><style>body{{font:16px system-ui;max-width:960px;margin:auto;padding:2rem;background:#090b14;color:#edf1ff}}header,article,section{{border:1px solid #29304b;border-radius:16px;padding:1.2rem;margin:1rem 0;background:#111527}}.score{{font-size:4rem;color:#63f5b5}}small{{color:#aeb9d6;word-break:break-word}}code{{color:#35d6ff}}</style><header><small>HARNESS AXIS · VERIFIED STATIC REVIEW</small><h1>{escape(run['target_name'])}</h1><div class='score'>{escape(str(score['score']))}<small>/100 evidence-capped</small></div><p>{escape(score['explanation'])}</p></header><section><h2>Coverage: {escape(str(coverage['status']))}</h2><p>{escape(str(coverage['files_observed']))} of {escape(str(coverage['files_discovered']))} discovered files observed; {escape(str(coverage['bytes_inspected_as_text']))} text bytes inspected.</p><ul>{zones}</ul><p><code>{escape(run['snapshot_id'])}</code></p></section><section><h2>Bounded findings</h2>{cards}</section><section><h2>Limits</h2><p>No target content was executed. Presence is not activation. Static references are not runtime traces. External inbound callers remain unknown.</p></section></html>"""


def write_manifest(directory: Path) -> None:
    lines = []
    for p in sorted(directory.rglob("*")):
        if p.is_file() and p.name != "MANIFEST.sha256":
            lines.append(f"{digest(p.read_bytes())}  {p.relative_to(directory).as_posix()}")
    atomic_text(directory / "MANIFEST.sha256", "\n".join(lines) + "\n")


def verify(directory: Path) -> dict[str, Any]:
    directory = directory.expanduser().resolve()
    manifest = directory / "MANIFEST.sha256"
    if not manifest.is_file() or manifest.is_symlink(): raise ValueError("MANIFEST.sha256 missing or unsafe")
    required = {"RUN.json", "COVERAGE.json", "TOPOLOGY.json", "SOURCE-SNAPSHOT.json", "OBSERVATIONS.jsonl", "WIRES.json", "SCORE.json", "FINDINGS.json", "LIMITATIONS.md", "HARNESS-AXIS.html"}
    checked_paths: set[str] = set()
    for line in manifest.read_text().splitlines():
        try:
            expected, rel = line.split("  ", 1)
        except ValueError:
            raise ValueError("malformed manifest line")
        pure = Path(rel)
        if pure.is_absolute() or ".." in pure.parts or rel in checked_paths:
            raise ValueError(f"unsafe manifest path: {rel}")
        p = directory / pure
        if not under(p, directory) or not p.is_file() or p.is_symlink() or digest(p.read_bytes()) != expected:
            raise ValueError(f"manifest mismatch: {rel}")
        checked_paths.add(rel)
    missing = required - checked_paths
    if missing: raise ValueError(f"required artifacts absent from manifest: {', '.join(sorted(missing))}")
    actual_paths: set[str] = set()
    for path in directory.rglob("*"):
        if path.is_symlink(): raise ValueError(f"unsafe symlink in run: {path.relative_to(directory).as_posix()}")
        if path.is_file() and path.name != "MANIFEST.sha256": actual_paths.add(path.relative_to(directory).as_posix())
    if actual_paths != checked_paths:
        extras = sorted(actual_paths - checked_paths)
        absent = sorted(checked_paths - actual_paths)
        raise ValueError(f"manifest inventory mismatch: extras={extras}, absent={absent}")
    run = json.loads((directory / "RUN.json").read_text())
    if not isinstance(run.get("target_path_id"), str) or not re.fullmatch(r"[a-f0-9]{64}", run["target_path_id"]): raise ValueError("run target identity token is missing or invalid")
    if run.get("target_mutated") is not False: raise ValueError("run does not assert target immutability")
    return {"ok": True, "artifacts": len(checked_paths), "status": run["status"], "snapshot_id": run["snapshot_id"]}


def review(target: Path, output: Path, max_files: int, max_bytes: int) -> dict[str, Any]:
    target = target.expanduser().resolve(); output = output.expanduser().resolve()
    if not target.is_dir(): raise ValueError("target must be a directory")
    if under(output, target): raise ValueError("output must be outside target")
    if output.exists(): raise ValueError("output must not already exist")
    before = scan(target, max_files, max_bytes)
    stage = Path(tempfile.mkdtemp(prefix="harness-axis-", dir=output.parent if output.parent.exists() else None))
    try:
        coverage = before["coverage"]; score = static_score(before)
        run = {"schema": SCHEMA, "created_at": now(), "target_name": target.name, "target_path_id": target_path_id(target), "status": coverage["status"], "mode": score["mode"], "snapshot_id": before["snapshot_id"], "target_mutated": False}
        atomic_text(stage / "RUN.json", canonical(run))
        atomic_text(stage / "COVERAGE.json", canonical(coverage))
        atomic_text(stage / "TOPOLOGY.json", canonical({"artifacts": before["artifacts"], "authorities": before["authorities"]}))
        atomic_text(stage / "SOURCE-SNAPSHOT.json", canonical({"snapshot_id": before["snapshot_id"], "artifacts": before["artifacts"]}))
        atomic_text(stage / "OBSERVATIONS.jsonl", "".join(json.dumps(o, sort_keys=True)+"\n" for o in before["observations"]))
        atomic_text(stage / "WIRES.json", canonical({"edges": [o for o in before["observations"] if o["type"] == "reference"], "external_inbound": "UNKNOWN"}))
        atomic_text(stage / "SCORE.json", canonical(score))
        atomic_text(stage / "FINDINGS.json", canonical(before["findings"]))
        atomic_text(stage / "LIMITATIONS.md", "# Limitations\n\n- Static-only review; no target content executed.\n- Presence is not activation.\n- External inbound dependencies are unknown.\n- Model-authored semantic review is not included in this mechanical alpha slice.\n")
        atomic_text(stage / "HARNESS-AXIS.html", render_atlas(run, coverage, score, before["findings"]))
        write_manifest(stage)
        after = scan(target, max_files, max_bytes)
        if after["snapshot_id"] != before["snapshot_id"]:
            raise RuntimeError("target changed during review")
        output.parent.mkdir(parents=True, exist_ok=True); os.replace(stage, output)
        return {"output": str(output), "status": run["status"], "score": score["score"], "findings": len(before["findings"]), "snapshot_id": run["snapshot_id"]}
    except Exception:
        shutil.rmtree(stage, ignore_errors=True); raise


def forge_plan(run_dir: Path, target: Path, change_file: Path, output: Path) -> dict[str, Any]:
    result = verify(run_dir)
    target, output = validate_output_boundary(run_dir, target, output)
    change = json.loads(change_file.read_text())
    paths = change.get("paths")
    if not isinstance(paths, list) or not paths or not all(isinstance(p,str) and p and not Path(p).is_absolute() and ".." not in Path(p).parts for p in paths):
        raise ValueError("change.paths must contain safe target-relative paths")
    wires = json.loads((run_dir / "WIRES.json").read_text())
    direct = [e for e in wires["edges"] if e.get("target") in paths]
    output.mkdir(parents=True)
    impact = {"baseline_snapshot_id": result["snapshot_id"], "changed_paths": paths, "direct_dependents": direct, "external_inbound": "UNKNOWN", "authority": "ANALYSIS_ONLY"}
    plan = {"status": "PLAN_ONLY", "mutation_supported": False, "baseline_snapshot_id": result["snapshot_id"], "change": change, "invariants": ["target remains recoverable", "authority and permissions do not weaken"], "required_tests": ["identical review before and after", "all direct callers resolve"], "rollback": "Required before any future apply implementation", "approval_required": True}
    approvals = {"items": [{"id": i+1, "path": p, "status": "PENDING"} for i,p in enumerate(paths)], "grants_mutation": False}
    atomic_text(output/"IMPACT.json", canonical(impact)); atomic_text(output/"PLAN.json", canonical(plan)); atomic_text(output/"APPROVALS.json", canonical(approvals)); write_manifest(output)
    return {"output": str(output), "status": "PLAN_ONLY", "direct_dependents": len(direct), "mutation_supported": False}
