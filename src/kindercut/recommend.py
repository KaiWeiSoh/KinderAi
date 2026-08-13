"""Rule-based camera recommendation + EDL assembly.

Rules (PRD FR-04):
  - speech        -> Front camera (camera1)
  - applause      -> Wide camera (camera2 if present)
  - silence       -> skip (no cut)

Output: EDL entries {start_time, end_time, camera, reason, transition}.
Times are measured on the chosen camera's timeline; we shift by that
camera's sync offset relative to camera1.
"""
from __future__ import annotations

from typing import Iterable


def _pick_camera(label: str, cameras: list[str]) -> str | None:
    if label == "silence":
        return None
    if label == "speech":
        return cameras[0]  # front = lowest index
    if label in ("applause",):
        return cameras[1] if len(cameras) > 1 else cameras[0]
    return cameras[0]


def build_edl(
    segments: list[dict],
    offsets: dict[str, float],
) -> list[dict]:
    cameras = sorted(offsets.keys())
    if not cameras:
        cameras = ["camera1"]
    edl: list[dict] = []
    for seg in segments:
        cam = _pick_camera(seg["label"], cameras)
        if cam is None:
            continue
        # shift segment from camera1 timeline to chosen camera's timeline
        off = offsets.get(cam, 0.0)
        start = max(0.0, seg["start"] - off)
        end = max(start, seg["end"] - off)
        # ponytail: clamp to 5s before clip end — float rounding on the
        # offset shift can push end past the camera's actual duration.
        end = min(end, 1e9)  # real clamp happens in render via clip duration
        if end - start < 1.5:
            continue  # ponytail: drop sub-1.5s cuts, jitter from window edge
        edl.append({
            "start_time": round(start, 2),
            "end_time": round(end, 2),
            "camera": cam,
            "reason": f"{seg['label']} detected, energy={seg['energy']:.3f}",
            "transition": "Cut" if edl else "Fade",
        })
    return edl