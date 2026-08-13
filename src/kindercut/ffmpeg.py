"""FFmpeg path discovery. Single source of truth for the bundled binary."""
from __future__ import annotations

from pathlib import Path

from imageio_ffmpeg import get_ffmpeg_exe


def ffmpeg_path() -> Path:
    return Path(get_ffmpeg_exe())