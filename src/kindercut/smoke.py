"""Smoke-test the render pipeline on a 3-cut EDL.

Run: PYTHONPATH=src python -m kindercut.smoke
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def main() -> None:
    edl_path = Path("work/edl.json")
    if not edl_path.exists():
        print("run `python -m kindercut detect ... && recommend` first")
        sys.exit(1)
    edl = json.loads(edl_path.read_text())
    sub = edl[:3]
    sub_path = Path("work/edl_smoke.json")
    sub_path.write_text(json.dumps(sub, indent=2))

    from kindercut.render import render
    out = Path("work/smoke.mp4")
    render(Path("work/ingest"), sub, out)
    print(f"smoke ok: {out} {out.stat().st_size // 1024} KB")
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)