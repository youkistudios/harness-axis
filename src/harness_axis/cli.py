from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import atomic_text, forge_plan, render_atlas, review, validate_output_boundary, verify


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="harness", description="Harness Axis read-only alpha")
    sub = p.add_subparsers(dest="command", required=True)
    r = sub.add_parser("review", help="create a read-only static review")
    r.add_argument("target"); r.add_argument("--output", required=True); r.add_argument("--max-files", type=int, default=5000); r.add_argument("--max-bytes", type=int, default=25_000_000)
    a = sub.add_parser("atlas", help="render an existing verified run")
    a.add_argument("run"); a.add_argument("--target", required=True); a.add_argument("--output", required=True)
    f = sub.add_parser("forge-plan", help="create an impact-aware plan; never mutates")
    f.add_argument("run"); f.add_argument("--target", required=True); f.add_argument("--change", required=True); f.add_argument("--output", required=True)
    v = sub.add_parser("verify", help="verify immutable run artifacts")
    v.add_argument("run")
    return p


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "review":
            result = review(Path(args.target), Path(args.output), args.max_files, args.max_bytes)
        elif args.command == "verify":
            result = verify(Path(args.run))
        elif args.command == "atlas":
            run_dir = Path(args.run).expanduser().resolve(); receipt = verify(run_dir)
            _, out = validate_output_boundary(run_dir, Path(args.target), Path(args.output))
            run = json.loads((run_dir / "RUN.json").read_text())
            coverage = json.loads((run_dir / "COVERAGE.json").read_text())
            score = json.loads((run_dir / "SCORE.json").read_text())
            findings = json.loads((run_dir / "FINDINGS.json").read_text())
            atomic_text(out, render_atlas(run, coverage, score, findings))
            result = {"output": str(out), "verified_source": str(run_dir), "snapshot_id": receipt["snapshot_id"]}
        else:
            result = forge_plan(Path(args.run), Path(args.target), Path(args.change), Path(args.output))
        print(json.dumps(result, indent=2)); return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc), "command": args.command}, indent=2), file=sys.stderr); return 2

if __name__ == "__main__":
    raise SystemExit(main())
