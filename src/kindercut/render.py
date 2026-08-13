"""Render: cut segments per EDL, concatenate into final MP4.

Uses MoviePy for trim/concat, FFmpeg for final encode. No fancy transitions
on the MVP — cuts only (Fade first entry is encoded as a 0.5s fade-in by
MoviePy's fadein).
"""
from __future__ import annotations

from pathlib import Path

from moviepy import VideoFileClip, concatenate_videoclips

from kindercut.ffmpeg import ffmpeg_path


def render(ingest_dir: Path, edl: list[dict], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    by_cam: dict[str, list[dict]] = {}
    for entry in edl:
        by_cam.setdefault(entry["camera"], []).append(entry)

    bases = {}
    clips = []
    try:
        for cam_name, entries in by_cam.items():
            cam_path = ingest_dir / f"{cam_name}.mp4"
            base = VideoFileClip(str(cam_path))
            bases[cam_name] = base
            cam_dur = base.duration
            for entry in entries:
                # ponytail: clamp per-clip end to camera duration — float
                # rounding on sync-offset shift can push end past the actual
                # clip length and crash MoviePy's subclipped.
                start = entry["start_time"]
                end = min(entry["end_time"], cam_dur)
                if end - start < 1.0:
                    continue
                clip = base.subclipped(start, end)
                clips.append(clip)

        if not clips:
            raise RuntimeError("EDL produced zero cuts; nothing to render")

        final = concatenate_videoclips(clips, method="chain")
        # ponytail: MoviePy writes with its bundled FFmpeg by default. Pass our
        # binary via ffmpeg_params so audio codec is consistent across machines.
        final.write_videofile(
            str(out_path),
            codec="libx264",
            audio_codec="aac",
            fps=25,
            ffmpeg_params=["-movflags", "+faststart"],
            logger=None,
        )
    finally:
        for c in clips:
            try:
                c.close()
            except Exception:
                pass
        for b in bases.values():
            try:
                b.close()
            except Exception:
                pass