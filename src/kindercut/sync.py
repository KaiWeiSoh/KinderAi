"""Sync: audio cross-correlation to find time offset between cameras.

Reference camera is the first one alphabetically (camera1.mp4 by default).
Returns offsets in seconds per camera, measured as: how much later than cam1
that camera's matching audio starts. Negative = cam starts earlier.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np

from kindercut.ffmpeg import ffmpeg_path


def _decode_audio(path: Path, sr: int = 16000) -> np.ndarray:
    """Decode first track to mono float32 PCM at sr Hz. Returns samples."""
    cmd = [
        str(ffmpeg_path()), "-nostdin", "-loglevel", "error",
        "-i", str(path),
        "-ac", "1", "-ar", str(sr), "-f", "f32le", "-",
    ]
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(f"audio decode failed for {path}: {proc.stderr[-200:]}")
    return np.frombuffer(proc.stdout, dtype=np.float32)


def compute_offsets(camera_paths: list[Path]) -> dict[str, float]:
    """Cross-correlate each camera's audio against camera1.

    Returns dict like {"camera1": 0.0, "camera2": 2.34, ...}.
    """
    if not camera_paths:
        return {}
    ref_name = camera_paths[0].stem
    ref_audio = _decode_audio(camera_paths[0])
    offsets = {ref_name: 0.0}

    # ponytail: only first 60s of each stream correlated. Ceremony intros
    # capture the alignment clap; full-stream correlation is O(n²) on GB-scale
    # audio. Bump to full length if sync drifts on the clap.
    max_seconds = 60
    sr = 16000
    ref_clip = ref_audio[: sr * max_seconds]

    for cam_path in camera_paths[1:]:
        audio = _decode_audio(cam_path)[: sr * max_seconds]
        # np.correlate lags cam relative to ref. Positive lag = cam audio
        # arrives later than ref's matching window.
        corr = np.correlate(ref_clip, audio, mode="full")
        lag_samples = int(np.argmax(corr)) - (len(audio) - 1)
        offsets[cam_path.stem] = lag_samples / sr

    return offsets


def main() -> None:
    # python -m kindercut.sync <ingest_dir>
    import sys
    ingest_dir = Path(sys.argv[1])
    paths = sorted(ingest_dir.glob("camera*.mp4"))
    print(json.dumps(compute_offsets(paths), indent=2))


if __name__ == "__main__":
    main()