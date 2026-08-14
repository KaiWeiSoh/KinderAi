# 🎬 KinderCut AI

> AI-Assisted Multi-Camera Kindergarten Graduation Video Editing Pipeline

KinderCut AI is a semi-automated video editing system designed to help teachers create professional graduation videos from multiple camera recordings. The platform reduces manual editing effort through video synchronization, segment detection, camera-angle recommendations, Editing Decision List (EDL) generation, and automated video rendering while maintaining complete human oversight over final editing decisions.

The project emphasizes responsible AI adoption by incorporating privacy protection, parental consent, legal compliance, copyright awareness, and human-in-the-loop decision making.

---

## 📌 Overview

Creating graduation videos from multiple cameras is a time-consuming process that requires:

- Reviewing several recordings
- Synchronizing footage
- Selecting camera angles
- Editing transitions
- Exporting the final video

KinderCut AI automates much of this workflow while ensuring teachers retain full control over all editing decisions.

---

## 🎯 Project Objectives

### 1. Reduce Editing Time
Decrease manual editing effort by at least **50%**.

### 2. Improve Editing Consistency
Provide intelligent camera-angle recommendations based on predefined editing rules.

### 3. Automate EDL Creation
Generate an editable Editing Decision List (EDL) automatically.

### 4. Maintain Human Oversight
Allow users to review, modify, accept, or reject all AI-generated suggestions.

### 5. Encourage Responsible AI Usage
Protect children's privacy and comply with ethical and legal requirements.

---

## 🚀 Features

### ✅ Multi-Camera Video Import
- Supports up to 4 MP4 video sources
- Local file processing

### ✅ Video Synchronization
- Audio clap detection
- Audio waveform correlation

### ✅ Segment Detection
Automatically identifies:

- Speeches
- Performances
- Applause
- Stage activities

### ✅ Camera Recommendation Engine

Example rules:

| Event Type | Recommended Camera |
|------------|-------------------|
| Speech | Front Camera |
| Performance | Wide Camera |
| Group Activity | Back Camera |

### ✅ Editing Decision List (EDL) Generation

Each edit includes:

- Start Time
- End Time
- Selected Camera
- Reason for Selection
- Transition Type

### ✅ Human Review Workflow

Users can:

- Accept recommendations
- Reject recommendations
- Change camera selections
- Adjust segment duration

### ✅ Video Rendering

Automatically generates a final MP4 containing:

- Opening title
- Camera transitions
- Subtitles or labels
- Closing credits

---

## 🏗 System Workflow

```text
Video Inputs
      │
      ▼
Synchronization
      │
      ▼
Segment Detection
      │
      ▼
Camera Recommendation
      │
      ▼
EDL Generation
      │
      ▼
Human Review
      │
      ▼
Video Rendering
      │
      ▼
Final MP4 Export
```

---

## 🖥 Technology Stack

### Development Tools

- Visual Studio Code
- GitHub
- GitHub Copilot

### Programming Language

- Python 3.12

### Core Libraries

| Library | Purpose |
|----------|----------|
| FFmpeg | Video processing and rendering |
| MoviePy | Video editing workflows |
| OpenCV | Video analysis |
| Whisper | Audio transcription and analysis |

### Data Formats

- JSON
- CSV
- MP4

---

## 📂 Project Structure

```text
KinderCutAI/
│
├── data/
│   ├── input_videos/
│   ├── output_videos/
│   └── edl/
│
├── src/
│   ├── importer/
│   ├── synchronizer/
│   ├── detector/
│   ├── recommender/
│   ├── edl_generator/
│   ├── review/
│   └── renderer/
│
├── docs/
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

## 📋 Functional Requirements

| ID | Requirement |
|-----|-------------|
| FR-01 | Import up to four MP4 files |
| FR-02 | Synchronize footage automatically |
| FR-03 | Detect important event segments |
| FR-04 | Recommend camera angles |
| FR-05 | Generate Editing Decision Lists |
| FR-06 | Support human review and modification |
| FR-07 | Render final MP4 video |

---

## ⚙ Non-Functional Requirements

### Performance
- Process a 2-minute project within 5 minutes.

### Reliability
- Original video files must remain unchanged.

### Security
- All processing occurs locally.

### Usability
- New users should learn the workflow within 15 minutes.

---

## 📝 Example EDL Output

```json
[
  {
    "start_time": "00:00:00",
    "end_time": "00:00:15",
    "camera": "Camera2",
    "reason": "Speaker visible",
    "transition": "Fade"
  },
  {
    "start_time": "00:00:15",
    "end_time": "00:00:30",
    "camera": "Camera4",
    "reason": "Audience overview",
    "transition": "Cut"
  }
]
```

---

## 🔒 Privacy & Ethical Considerations

KinderCut AI is specifically designed for environments involving children.

### Children's Privacy

- Restrict access to raw recordings
- Store media securely
- Delete media when no longer needed
- Process videos locally whenever possible

### Human-in-the-Loop (HITL)

The system **never performs fully autonomous editing**.

All AI-generated recommendations require human review and approval before final rendering.

### Fair Representation

The recommendation engine should avoid focusing excessively on only a small subset of children.

### Transparency

Users should clearly understand which editing decisions were generated by AI.

---

## ⚖ Legal Compliance

### PDPA 2010 Compliance

Personal data includes:

- Facial images
- Voice recordings
- Student names
- School information

### Parental Consent

Consent should cover:

- Recording activities
- Video editing
- AI-assisted processing
- Video sharing and publication

### Copyright Compliance

Only royalty-free assets should be used.

Recommended sources:

- Pixabay Music
- YouTube Audio Library

---

## 📄 Software Licenses

| Software | License |
|-----------|----------|
| FFmpeg | LGPL / GPL |
| MoviePy | MIT |
| OpenCV | Apache 2.0 |
| Whisper | MIT |

---

## ⚠ Risks and Mitigation

| Risk | Mitigation |
|--------|------------|
| Incorrect camera recommendation | Human review |
| Synchronization errors | Manual adjustment |
| Missing important moments | Teacher approval |
| Privacy breach | Local-only processing |
| Copyright infringement | Royalty-free assets |

---

## ✅ Success Criteria

The project is considered successful when:

- Multi-camera footage imports successfully
- Video synchronization functions correctly
- EDL is generated automatically
- At least three camera switches are demonstrated
- Human review workflow is implemented
- Final MP4 export is completed successfully
- Privacy and ethical requirements are documented

---

## 🛣 Roadmap

### MVP (1 Week)

| Day | Task |
|------|------|
| Day 1 | Project setup and repository creation |
| Day 2 | Video import and synchronization |
| Day 3 | Segment detection and recommendations |
| Day 4 | EDL generation and review workflow |
| Day 5 | Rendering and MP4 export |
| Day 6 | Testing and bug fixing |
| Day 7 | Documentation and presentation |

### Future Enhancements

- Automatic subtitle generation
- Emotion-aware scene detection
- Smarter recommendation algorithms
- Web-based review dashboard
- Multi-language subtitle support
- Secure cloud collaboration
- Advanced editing templates

---

## 🎓 Academic Context

**Course:** BTIS3053 Social & Professional Issues

KinderCut AI demonstrates how AI can be applied responsibly in educational environments by balancing automation with human accountability, privacy protection, and ethical decision making.

---

## 👥 Authors

Developed as part of the BTIS3053 Social & Professional Issues project.

### Project Name
**KinderCut AI**

### Version
**1.0
