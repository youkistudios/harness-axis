#!/usr/bin/env python3
import argparse, hashlib, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).parents[1]
SKILLS = ("harness-score", "harness-atlas", "harness-forge")

def build(out: Path):
    out.mkdir(parents=True, exist_ok=True); sums=[]
    for skill in SKILLS:
        dest=out/f"{skill}.skill.zip"
        with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
            p=ROOT/"skills"/skill/"SKILL.md"; info=zipfile.ZipInfo(f"{skill}/SKILL.md",(2026,1,1,0,0,0)); info.external_attr=0o644<<16; z.writestr(info,p.read_bytes())
        sums.append(f"{hashlib.sha256(dest.read_bytes()).hexdigest()}  {dest.name}")
    (out/"SHA256SUMS").write_text("\n".join(sums)+"\n")

def fingerprint(out: Path): return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir()}

def main():
    ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(required=True); g.add_argument("--write",action="store_true"); g.add_argument("--check",action="store_true"); a=ap.parse_args()
    if a.write:
        build(ROOT/"dist"); print("wrote deterministic skill archives"); return
    with tempfile.TemporaryDirectory() as x, tempfile.TemporaryDirectory() as y:
        build(Path(x)); build(Path(y)); assert fingerprint(Path(x))==fingerprint(Path(y))
    print("distribution reproducibility check passed")
if __name__=="__main__": main()
