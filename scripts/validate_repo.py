#!/usr/bin/env python3
"""Dependency-free repository validation for the Harness Axis public foundation."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "LICENSE", "NOTICE", "SECURITY.md", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "CITATION.cff", "CHANGELOG.md", "PROVENANCE.md",
    "THREAT-MODEL.md", "SUPPORT.md", "docs/index.html", "docs/styles.css",
    "assets/harness-axis-header.svg", "provenance/COMPONENTS.json",
    "provenance/IMPLEMENTATION-SOURCES.json", "pyproject.toml", "VERSION",
    "src/harness_axis/core.py", "skills/harness-score/SKILL.md",
    "skills/harness-atlas/SKILL.md", "skills/harness-forge/SKILL.md", "tests/run.sh",
]
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^]]+\]\(([^)]+)\)")
HTML_REF = re.compile(r"(?:href|src)=[\"']([^\"']+)[\"']")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        fail(f"missing required file: {relative}")

try:
    ledger = json.loads((ROOT / "provenance/COMPONENTS.json").read_text())
    if ledger.get("schema_version") != "1.0.0":
        fail("unsupported provenance schema_version")
    if not ledger.get("components"):
        fail("provenance ledger has no components")
    for component in ledger.get("components", []):
        for field in ("id", "path_globs", "owner", "authors", "implementation_origin", "imported_source_bytes", "imported_git_history", "license_authority"):
            if field not in component:
                fail(f"provenance component {component.get('id', '<unknown>')} missing {field}")
        if component.get("imported_source_bytes") is not False or component.get("imported_git_history") is not False:
            fail(f"component {component.get('id')} is not admissible to this newly authored tree")
except (OSError, json.JSONDecodeError) as exc:
    fail(f"invalid provenance ledger: {exc}")

for svg in [ROOT / "assets/harness-axis-header.svg", ROOT / "docs/assets/favicon.svg"]:
    try:
        ET.parse(svg)
    except (OSError, ET.ParseError) as exc:
        fail(f"invalid SVG {svg.relative_to(ROOT)}: {exc}")

for md in ROOT.rglob("*.md"):
    text = md.read_text(errors="replace")
    for target in MARKDOWN_LINK.findall(text):
        target = target.strip().split("#", 1)[0]
        if not target or "://" in target or target.startswith(("mailto:", "#")):
            continue
        candidate = (md.parent / target).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            fail(f"link escapes repository: {md.relative_to(ROOT)} -> {target}")
            continue
        if not candidate.exists():
            fail(f"broken local link: {md.relative_to(ROOT)} -> {target}")

site_index = ROOT / "docs/index.html"
if site_index.exists():
    for target in HTML_REF.findall(site_index.read_text(errors="replace")):
        target = target.split("#", 1)[0]
        if not target or "://" in target or target.startswith(("mailto:", "#")):
            continue
        # Header artwork is copied from root assets during the Pages build.
        candidate = ROOT / "assets" / target.removeprefix("assets/") if target == "assets/harness-axis-header.svg" else site_index.parent / target
        if not candidate.exists():
            fail(f"broken site reference: {target}")

readme = (ROOT / "README.md").read_text(errors="replace") if (ROOT / "README.md").exists() else ""
# Keep the public README focused on the three user-facing skills. Internal engine
# module names are documented in architecture material and need not burden the entry page.
for required_phrase in ("Harness Score", "Harness Atlas", "Harness Forge", "executable alpha"):
    if required_phrase not in readme:
        fail(f"README missing status/product phrase: {required_phrase}")

if errors:
    print("Harness Axis validation FAILED", file=sys.stderr)
    for error in errors:
        print(f"- {error}", file=sys.stderr)
    raise SystemExit(1)

print(f"Harness Axis validation passed ({len(REQUIRED)} required files, {len(ledger['components'])} provenance components).")
