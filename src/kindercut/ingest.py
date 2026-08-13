"""Ingest: concat per-camera MTS segments into a single MP4 per camera."""
from __future__ import annotations

import subprocess
from pathlib import Path

from kindercut.ffmpeg import ffmpeg_path


def concat_mts(clips: list[Path], out_mp4: Path) -> float:
    """Concatenate MTS clips into a single MP4, re-encoding audio to AAC.

    ponytail: AVCHD PCM-bluray audio can't live in MP4 — must re-encode.
    Video stream copies (no quality loss, ~10x faster than transcoding).
    Re-encoding all video would take ~hour per camera; copy saves that.
    """
    if len(clips) == 1:
        inputs = ["-i", str(clips[0])]
    else:
        list_file = out_mp4.with_suffix(".txt")
        list_file.write_text(
            "\n".join(f"file '{p.resolve().as_posix()}'" for p in clips)
        )
        inputs = ["-f", "concat", "-safe", "0", "-i", str(list_file)]
    cmd = [
        str(ffmpeg_path()), "-y", *inputs,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(out_mp4),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg concat failed: {proc.stderr[-500:]}")
    return _probe_duration(out_mp4)


def _probe_duration(path: Path) -> float:
    proc = subprocess.run(
        [str(ffmpeg_path()), "-i", str(path)],
        capture_output=True, text=True,
    )
    for line in proc.stderr.splitlines():
        if "Duration" in line:
            h, m, s = line.split("Duration:")[1].split(",")[0].split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    raise RuntimeError(f"could not parse duration for {path}")