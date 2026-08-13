"""Minimal CLI for KinderCut pipeline.

Stages (run in order):
  1) ingest  - concatenate per-camera MTS files, probe durations
  2) sync    - cross-correlate audio offsets between cameras
  3) detect  - split audio into speech/silence/applause segments
  4) recommend - rule-based camera pick per segment, emit EDL JSON
  5) review  - pause for human edits to EDL.json (skipped if --auto-approve)
  6) render  - cut segments per EDL, concat into final MP4

Usage:
  python -m kindercut all --camera1-dir camera_1 --camera2-dir camera_2 --out work/
  python -m kindercut <stage> ...
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from kindercut import detect, ingest, recommend, render, sync


def cmd_ingest(args: argparse.Namespace) -> None:
    out = Path(args.out) / "ingest"
    out.mkdir(parents=True, exist_ok=True)
    cameras = {1: Path(args.camera1_dir), 2: Path(args.camera2_dir)}
    if args.camera3_dir:
        cameras[3] = Path(args.camera3_dir)
    if args.camera4_dir:
        cameras[4] = Path(args.camera4_dir)
    for cam_id, cam_dir in cameras.items():
        mts_files = sorted(cam_dir.glob("*.MTS"))
        if not mts_files:
            print(f"cam{cam_id}: no .MTS in {cam_dir}", file=sys.stderr)
            continue
        mp4_path = out / f"camera{cam_id}.mp4"
        duration = ingest.concat_mts(mts_files, mp4_path)
        print(f"cam{cam_id}: {len(mts_files)} clips -> {mp4_path.name} ({duration:.1f}s)")


def cmd_sync(args: argparse.Namespace) -> None:
    ingest_dir = Path(args.ingest_dir)
    camera_paths = sorted(ingest_dir.glob("camera*.mp4"))
    offsets = sync.compute_offsets(camera_paths)
    out = ingest_dir / "sync.json"
    out.write_text(json.dumps(offsets, indent=2))
    print(f"wrote {out}: offsets relative to camera1")


def cmd_detect(args: argparse.Namespace) -> None:
    ingest_dir = Path(args.ingest_dir)
    camera_paths = sorted(ingest_dir.glob("camera*.mp4"))
    segments = detect.detect_segments(camera_paths, fps=args.fps)
    out = Path(args.out) / "segments.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(segments, indent=2))
    print(f"wrote {out}: {len(segments)} segments")


def cmd_recommend(args: argparse.Namespace) -> None:
    segments_path = Path(args.segments)
    segments = json.loads(segments_path.read_text())
    sync_path = Path(args.sync) if args.sync else None
    offsets = json.loads(sync_path.read_text()) if sync_path else {}
    edl = recommend.build_edl(segments, offsets)
    out = segments_path.parent / "edl.json"
    out.write_text(json.dumps(edl, indent=2))
    print(f"wrote {out}: {len(edl)} cuts")


def cmd_review(args: argparse.Namespace) -> None:
    edl_path = Path(args.edl)
    if args.auto_approve:
        print(f"--auto-approve: skipping review of {edl_path}")
        return
    print(f"open {edl_path}, edit, then re-run render stage")


def cmd_render(args: argparse.Namespace) -> None:
    ingest_dir = Path(args.ingest_dir)
    edl = json.loads(Path(args.edl).read_text())
    out = Path(args.out)
    render.render(ingest_dir, edl, out)
    print(f"wrote {out}")


def cmd_all(args: argparse.Namespace) -> None:
    cmd_ingest(args)
    cmd_sync(args)
    cmd_detect(args)
    cmd_recommend(args)
    cmd_review(args)
    cmd_render(args)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="kindercut")
    sub = p.add_subparsers(dest="cmd", required=True)

    # Shared flags — added to every subparser so each stage gets its own args.
    # ponytail: parent-only args get stripped by subparsers in argparse 3.14.
    shared = [
        ("--camera1-dir", "camera_1"),
        ("--camera2-dir", "camera_2"),
        ("--camera3-dir", None),
        ("--camera4-dir", None),
        ("--ingest-dir", "work/ingest"),
        ("--out", "work"),
        ("--fps", 25),
        ("--sync", None),
        ("--segments", None),
        ("--edl", None),
        ("--auto-approve", False),
    ]

    def add_common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--camera1-dir", default="camera_1")
        sp.add_argument("--camera2-dir", default="camera_2")
        sp.add_argument("--camera3-dir", default=None)
        sp.add_argument("--camera4-dir", default=None)
        sp.add_argument("--ingest-dir", default="work/ingest")
        sp.add_argument("--out", default="work")
        sp.add_argument("--fps", type=int, default=25)
        sp.add_argument("--sync", default=None)
        sp.add_argument("--segments", default=None)
        sp.add_argument("--edl", default=None)
        sp.add_argument("--auto-approve", action="store_true")

    targets = [
        ("ingest", cmd_ingest),
        ("sync", cmd_sync),
        ("detect", cmd_detect),
        ("recommend", cmd_recommend),
        ("review", cmd_review),
        ("render", cmd_render),
        ("all", cmd_all),
    ]
    for name, fn in targets:
        sp = sub.add_parser(name)
        add_common(sp)
        sp.set_defaults(func=fn)

    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()