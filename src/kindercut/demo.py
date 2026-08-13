"""Self-check demo for non-trivial classifier logic.

Run: python -m kindercut.demo
Exits non-zero if a check fails. Kept under 20 lines per ponytail rule
(trivial one-liners exempt; this is the smallest thing that fails if
recommend/detect regress).
"""
from __future__ import annotations

import sys

from kindercut.recommend import _pick_camera
from kindercut.detect import _classify
import numpy as np


def main() -> None:
    # recommend: speech -> camera1, applause -> camera2, silence -> None
    cams = ["camera1", "camera2"]
    assert _pick_camera("speech", cams) == "camera1"
    assert _pick_camera("applause", cams) == "camera2"
    assert _pick_camera("silence", cams) is None

    # detect: silent window below threshold
    rms = np.array([0.001, 0.05, 0.10])
    zcr = np.array([0.05, 0.05, 0.20])
    labels = _classify(rms, zcr)
    assert labels == ["silence", "speech", "applause"], labels

    print("demo ok")
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)