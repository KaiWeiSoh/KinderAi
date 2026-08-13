# Product Requirements Document (PRD)

# KinderCut AI
### AI-Assisted Multi-Camera Kindergarten Graduation Video Editing Pipeline

**Version:** 1.0  
**Project Type:** Prototype (6-Week Assignment, 1-Week MVP)  
**Course:** BTIS3053 Social & Professional Issues

---

# 1. Executive Summary

KinderCut AI is a semi-automated video editing system designed to help teachers create graduation videos from multiple camera recordings. The system reduces manual editing effort through video synchronization, camera-angle recommendations, Editing Decision List (EDL) generation, and automated video rendering while maintaining human oversight throughout the editing process.

The project emphasizes technical functionality alongside privacy protection, parental consent, copyright compliance, software licensing, and professional responsibility.

---

# 2. Product Vision

To provide a responsible and efficient AI-assisted video editing solution that reduces teacher workload while protecting children's privacy and ensuring human control over all final editing decisions.

---

# 3. Problem Statement

Kindergarten graduation ceremonies are often recorded from multiple camera angles. Teachers must manually review, synchronize, switch camera views, and edit footage into a final video.

This process is:

- Time-consuming
- Repetitive
- Prone to human error
- Difficult for users with limited editing experience

A semi-automated solution is needed to assist with editing while ensuring privacy, fairness, and accountability.

---

# 4. Product Objectives

### O1. Reduce Editing Time
Reduce manual video editing effort by at least 50%.

### O2. Improve Editing Consistency
Provide camera-switch recommendations based on predefined rules.

### O3. Generate EDL Automatically
Create an Editing Decision List (EDL) for review and approval.

### O4. Maintain Human Oversight
Allow users to review and modify all AI-generated decisions.

### O5. Promote Responsible AI Usage
Protect children's privacy and comply with legal and ethical requirements.

---

# 5. Stakeholder Analysis

## Primary Stakeholders

### Teachers
- Create graduation videos
- Review editing recommendations
- Approve final output

### Kindergarten Management
- Ensure privacy compliance
- Oversee video publication

## Secondary Stakeholders

### Parents
- Provide consent
- Expect secure handling of children's data

### Children
- Require privacy protection
- Require fair representation in the final video

---

# 6. Product Scope

## In Scope

- Import multi-camera videos
- Synchronize footage
- Detect useful segments
- Recommend camera angles
- Generate EDL
- Human review and approval
- MP4 video export

## Out of Scope

- Live video editing
- Facial recognition
- Fully autonomous editing
- Commercial deployment
- Cloud-based processing of children's videos

---

# 7. Functional Requirements

## FR-01 Video Import

The system shall import up to four MP4 video files.

---

## FR-02 Video Synchronization

The system shall synchronize videos using audio clap detection or audio correlation.

---

## FR-03 Segment Detection

The system shall identify important video segments such as:

- Speeches
- Performances
- Applause
- Stage activities

---

## FR-04 Camera Recommendation

The system shall recommend a suitable camera angle for each segment based on predefined rules.

Example:

- Speech → Front Camera
- Performance → Wide Camera
- Group Activity → Back Camera

---

## FR-05 EDL Generation

The system shall generate an Editing Decision List containing:

- Start Time
- End Time
- Selected Camera
- Reason for Selection
- Transition Type

---

## FR-06 Human Review

The system shall allow users to:

- Accept recommendations
- Reject recommendations
- Change camera selection
- Modify segment duration

---

## FR-07 Video Rendering

The system shall generate a final MP4 video containing:

- Opening title
- Camera transitions
- Subtitle or label
- Closing credits

---

# 8. Non-Functional Requirements

## Performance

- Process a 2-minute project in less than 5 minutes.

## Reliability

- Original video files shall remain unchanged.

## Security

- All processing shall occur locally.

## Usability

- Users should learn the system within 15 minutes.

---

# 9. System Workflow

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

# 10. EDL Design

Example:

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

# 11. Technology Stack

## Development Tools

- Visual Studio Code
- GitHub Copilot
- GitHub

## Programming Language

- Python 3.12

## Libraries

- FFmpeg
- MoviePy
- OpenCV
- Whisper

## Data Formats

- JSON
- CSV

---

# 12. MVP Roadmap

The Minimum Viable Product (MVP) will be completed within **1 week**.

| Day | Activity |
|------|----------|
| Day 1 | Project Setup, Environment Configuration, GitHub Repository |
| Day 2 | Video Import and Synchronization Module |
| Day 3 | Segment Detection and Camera Recommendation Logic |
| Day 4 | EDL Generation and Human Review Workflow |
| Day 5 | Video Rendering and MP4 Export |
| Day 6 | Testing, Bug Fixing and Evaluation |
| Day 7 | Documentation, Screenshots and Presentation Preparation |

## MVP Deliverables

By the end of the week, the system shall be able to:

- Import 2–4 camera videos
- Synchronize footage
- Detect useful segments
- Recommend camera switches
- Generate EDL
- Support human review
- Export a final MP4 video

---

# 13. Ethical Requirements

## Children's Privacy

- Restrict access to raw footage.
- Store files securely.
- Delete files when no longer required.

## Human-in-the-Loop

All AI-generated recommendations must be reviewed and approved by a human editor before final rendering.

## Fair Representation

The system should avoid excessive focus on only a small group of children.

## Transparency

The system must clearly indicate that editing recommendations are AI-assisted.

---

# 14. Legal and Compliance Requirements

## PDPA 2010

The project shall treat the following as personal data:

- Facial images
- Voices
- Names
- School information

## Consent

Parental consent should cover:

- Recording
- Editing
- AI-assisted processing
- Video sharing

## Copyright

Only royalty-free music and media assets should be used.

Examples:

- Pixabay Music
- YouTube Audio Library

---

# 15. Software Licensing

| Tool | License |
|--------|----------|
| FFmpeg | LGPL/GPL |
| MoviePy | MIT |
| OpenCV | Apache 2.0 |
| Whisper | MIT |

---

# 16. Risks and Mitigation

| Risk | Mitigation |
|--------|----------|
| Incorrect camera selection | Human review |
| Synchronization errors | Manual adjustment |
| Missing important moments | Teacher approval |
| Privacy breach | Local processing only |
| Copyright infringement | Use royalty-free assets |

---

# 17. Success Criteria

The project is considered successful when:

- Multi-camera videos are imported successfully.
- Footage is synchronized correctly.
- EDL is generated automatically.
- At least 3 camera switches occur.
- Human review is demonstrated.
- Final MP4 video is exported successfully.
- Privacy, ethical, legal, and licensing requirements are documented.

---

# 18. Future Enhancements

Potential future improvements include:

- Automatic subtitle generation
- Emotion-aware scene detection
- Enhanced camera recommendation algorithms
- Web-based review dashboard
- Multi-language subtitle support
- Secure cloud collaboration features

# 19. Conclusion

KinderCut AI is a semi-automated multi-camera video editing solution designed to reduce the workload involved in producing kindergarten graduation videos. By combining video synchronization, intelligent camera recommendations, EDL generation, human review, and automated rendering, the system provides a practical workflow for creating professional graduation videos efficiently.

The proposed solution balances technical automation with ethical and professional responsibility. Instead of fully replacing human editors, KinderCut AI adopts a Human-in-the-Loop (HITL) approach, ensuring that all AI-generated recommendations remain subject to human review and approval. This helps reduce errors, improve fairness, and maintain accountability throughout the editing process.

The project also addresses important social and professional issues, including children's privacy, parental consent, PDPA 2010 compliance, copyright awareness, software licensing, and responsible AI usage. Through local processing and controlled access to video footage, the system promotes safe and ethical handling of sensitive data.

As a prototype, KinderCut AI demonstrates how AI-assisted tools can support educators and institutions while keeping humans in control of the final outcome. Future enhancements may further improve editing accuracy, automation capabilities, and user experience while continuing to uphold privacy, transparency, and professional standards.