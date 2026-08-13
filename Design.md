# KinderCut AI System Design

## Document Information

| Item | Details |
|--------|--------|
| Project | KinderCut AI |
| Version | 1.0 |
| Document Type | System Design Specification |
| Design Approach | Human-in-the-Loop (HITL) + Harness Engineering |
| Technology Stack | Python, FFmpeg, MoviePy, OpenCV, Whisper |
| Deployment Model | Local Desktop Application |

---

# 1. Introduction

## 1.1 Purpose

This document describes the detailed design of KinderCut AI, a semi-automated multi-camera video editing system for kindergarten graduation ceremonies.

The system assists teachers by:

- Synchronizing multiple videos
- Detecting important ceremony segments
- Recommending camera angles
- Generating an Editing Decision List (EDL)
- Supporting human review
- Rendering the final graduation video

The design follows Human-in-the-Loop (HITL) and Harness Engineering principles to ensure accountability, transparency, privacy protection, and human control over all final editing decisions.

---

# 2. Design Goals

## DG-01 Reduce Teacher Workload

Automate repetitive editing tasks while preserving editing quality.

## DG-02 Maintain Human Control

Teachers remain responsible for approving all editing decisions.

## DG-03 Ensure Explainability

Every recommendation must include an explanation.

## DG-04 Protect Children's Privacy

All processing occurs locally without cloud-based video storage.

## DG-05 Support Future Expansion

The design should allow future addition of:

- Subtitle generation
- Advanced AI recommendations
- Web dashboards
- Multi-language support

---

# 3. System Design Overview

```text
┌───────────────────────┐
│       Teacher UI      │
└────────────┬──────────┘
             │
             ▼
┌───────────────────────┐
│  Workflow Controller  │
└────────────┬──────────┘
             │
 ┌───────────┼────────────┐
 │           │            │
 ▼           ▼            ▼

Sync      Detection    Rendering
Engine    Engine       Engine

             │
             ▼

 Recommendation Engine
             │
             ▼

 Harness Validation Layer
             │
             ▼

      EDL Generator
             │
             ▼

      Human Review
             │
             ▼

       MP4 Export