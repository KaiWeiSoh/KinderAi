"""Segment detection on camera1's audio.

Rule: compute short-time RMS energy. Classify each window:
  - applause = high energy + high zero-crossing rate (cheering noise)
  - speech   = medium-high energy, low ZCR (voice)
  - silence  = low energy

Then merge adjacent same-class windows, drop noise < 2s, return segment list.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from kindercut.sync import _decode_audio


SR = 16000
WIN_S = 0.5          # 500ms windows
ENERGY_SPEECH = 0.02
ENERGY_LOUD = 0.08
ZCR_SPEECH_MAX = 0.10
ZCR_NOISE_MIN = 0.18
MIN_SEG_S = 2.0


def _classify(rms: np.ndarray, zcr: np.ndarray) -> list[str]:
    out = []
    for r, z in zip(rms, zcr):
        if r < ENERGY_SPEECH:
            out.append("silence")
        elif r > ENERGY_LOUD and z > ZCR_NOISE_MIN:
            out.append("applause")
        elif z < ZCR_SPEECH_MAX:
            out.append("speech")
        else:
            out.append("applause")  # loud + high ZCR = crowd
    return out


def detect_segments(camera_paths: list[Path], fps: int = 25) -> list[dict]:
    """Detect segments from the reference camera (first path)."""
    if not camera_paths:
        return []
    audio = _decode_audio(camera_paths[0])
    win = int(SR * WIN_S)
    n = len(audio) // win
    audio = audio[: n * win].reshape(n, win)

    rms = np.sqrt(np.mean(audio ** 2, axis=1))
    # zero crossings per sample
    zcr = np.mean(np.abs(np.diff(np.sign(audio), axis=1)) > 0, axis=1)

    labels = _classify(rms, zcr)

    segments: list[dict] = []
    if not labels:
        return segments

    cur_label = labels[0]
    cur_start = 0.0
    for i in range(1, len(labels)):
        if labels[i] != cur_label:
            cur_end = i * WIN_S
            if cur_end - cur_start >= MIN_SEG_S:
                segments.append({
                    "start": cur_start,
                    "end": cur_end,
                    "label": cur_label,
                    "energy": float(rms[max(0, i - 1)]),
                })
            cur_label = labels[i]
            cur_start = cur_end
    # tail
    cur_end = float(len(labels)) * WIN_S
    if cur_end - cur_start >= MIN_SEG_S:
        segments.append({
            "start": cur_start,
            "end": cur_end,
            "label": cur_label,
            "energy": float(rms[-1]),
        })
    return segments