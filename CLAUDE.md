# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project: KinderCut AI

Semi-automated multi-camera video editing system for kindergarten graduation ceremonies. Teachers are the final decision makers — AI produces recommendations only. All processing is local.

Read `PRD_KinderAi.md`, `Architecture.md`, and `Design.md` for the full specification.

## Repository State

This repo currently holds only spec documents and raw input assets — no source code yet.

- `PRD_KinderAi.md` — product requirements, EDL schema, MVP roadmap, ethical/legal constraints
- `Architecture.md` — architectural principles (HITL, Harness Engineering, Privacy by Design)
- `Design.md` — pipeline diagram and module breakdown
- `camera_1/`, `camera_2/` — MTS source footage from a kindergarten graduation ceremony (2 cameras, multiple segments each)
- `full_ceremony_720p.mp4` — pre-rendered reference output (1 GB)

Filenames follow the pattern `20230211_JB_KGgraduation_Camera{N}_{NNN}.MTS` (note spaces in some filenames — quote paths).

## Planned Architecture (from Design.md)

Linear pipeline, no source files exist yet:

1. Teacher UI → 2. Workflow Controller → 3. Sync Engine → 4. Detection Engine → 5. Rendering Engine → 6. Recommendation Engine → 7. Harness Validation Layer → 8. EDL Generator → 9. Human Review → 10. MP4 Export

When implementing, build modules in pipeline order. The Harness Validation Layer sits between AI recommendations and the EDL — rule validation, approval workflow, audit logging, safe-rendering controls. Nothing reaches EDL without passing it.

## Tech Stack (locked in PRD §11)

- Python 3.12
- FFmpeg (LGPL/GPL) — decoding MTS, MP4 export
- MoviePy (MIT) — compositing, transitions
- OpenCV (Apache 2.0) — frame analysis, scene detection
- Whisper (MIT) — speech/audio segment detection
- Data formats: JSON (EDL), CSV

## Hard Constraints (from PRD §13–16 and Architecture.md)

- **No cloud upload of children's footage.** All processing local.
- **No auto-render.** No MP4 is produced without explicit human approval of the EDL.
- **No facial recognition.** Out of scope per PRD §6.
- **PDPA 2010**: facial images, voices, names, school info are personal data.
- **Copyright**: only royalty-free assets (Pixabay, YouTube Audio Library).
- **Originals stay untouched.** Source MTS files are read-only inputs.
- **Every recommendation carries a `reason` field.** No black-box suggestions.

## EDL Format (PRD §10)

JSON array of segments. Required fields per entry:

```json
{
  "start_time": "00:00:00",
  "end_time":   "00:00:15",
  "camera":     "Camera2",
  "reason":     "Speaker visible",
  "transition": "Fade"
}
```

## Camera Recommendation Rules (PRD FR-04)

Rule-based, not ML-derived:

- Speech → Front Camera
- Performance → Wide Camera
- Group Activity → Back Camera

## Performance Target

Process a 2-minute project in under 5 minutes. Source footage here totals ~6 GB across both cameras — plan probe/decoding budgets accordingly.

## MVP Scope (PRD §12)

Day-by-day build order: setup → sync → detection+recommendation → EDL+review → render → test → docs. MVP must produce a final MP4 with at least 3 camera switches, all reviewed by a human.

## Working With the Footage

The `.MTS` files are AVCHD — they need FFmpeg/stream demuxing, not direct OpenCV read. Probe with `ffprobe` before processing. Files in `camera_1/` are split across 8 segments (some >2 GB each); `camera_2/` across 2 segments. Concatenate per-camera before sync if the workflow expects single-per-camera inputs.

## Build / Run / Test

Python 3.14 in use (PRD specified 3.12 but only 3.14 is installed; deps install clean). Deps: `numpy`, `opencv-python`, `imageio`, `imageio-ffmpeg`, `moviepy`. FFmpeg comes bundled via `imageio-ffmpeg` — no system install needed.

```bash
python -m pip install -r requirements.txt

# full pipeline (ingest -> sync -> detect -> recommend -> render)
PYTHONPATH=src python -m kindercut all \
  --camera1-dir camera_1 --camera2-dir camera_2 \
  --ingest-dir work/ingest --out work \
  --auto-approve

# run stages individually
PYTHONPATH=src python -m kindercut <ingest|sync|detect|recommend|review|render> [args]

# self-check (asserts recommend+detect classifiers)
PYTHONPATH=src python -m kindercut.demo

# smoke-test render (3 cuts)
PYTHONPATH=src python -m kindercut.smoke
```

Outputs land in `work/`:
- `work/ingest/camera{1,2}.mp4` — concatenated per-camera sources (MTS -> MP4/AAC, video stream copied)
- `work/ingest/sync.json` — `{camera1: 0.0, camera2: -17.3, ...}` (seconds each camera is shifted vs camera1)
- `work/segments.json` — detected segments `{start, end, label, energy}` where label ∈ {speech, applause, silence}
- `work/edl.json` — final EDL; **edit this by hand for the human-review stage**, then re-run `render`
- `work/final.mp4` — rendered output

## Known Performance Notes

- Full pipeline on the bundled 41-min ceremony footage: ingest ~70s, sync ~3-5 min, detect ~5s, recommend instant, render ~30 min. Dominated by MoviePy's frame-by-frame `subclipped` reads over 294 cuts. Single-shot edit cuts are N^2 in MoviePy; for production, swap to `ffmpeg` filter-graph cuts (`select`/`trim` + `concat`).
- First ingest run also re-encodes PCM-bluray audio to AAC (video stream copies).

## Source Layout

```
src/kindercut/
  __main__.py   CLI dispatch
  ingest.py     concat per-camera MTS -> MP4 (audio re-encoded to AAC)
  sync.py       audio cross-correlation, camera1 as reference
  detect.py     short-time RMS + ZCR -> speech/applause/silence windows
  recommend.py  rule-based camera pick, EDL assembly, sync-offset shift
  render.py     MoviePy trim + concat, x264 + AAC encode
  ffmpeg.py     bundled ffmpeg path discovery (imageio-ffmpeg)
  demo.py       self-check assertions on classifier logic
  smoke.py      end-to-end render test on 3 cuts
```
