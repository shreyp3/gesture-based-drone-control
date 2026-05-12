# Semi-Autonomous Robot Car (SARC)

A robotics platform built by retrofitting a commercial Traxxas RC car with a custom embedded control architecture. The stock radio-control system was replaced entirely with a two-layer compute stack enabling real-time computer vision, offline voice recognition, and autonomous target-following behavior.

---

## System Overview

The system is split into two distinct layers, mirroring architectures found in autonomous vehicles and industrial robotics:

| Layer | Hardware | Responsibility |
|---|---|---|
| High-Level Intelligence | Raspberry Pi | Perception, decision-making, behavioral logic |
| Real-Time Control | Arduino | PWM generation, ESC actuation, steering servo control |

The Raspberry Pi handles all sensor processing and command generation. The Arduino executes those commands with the timing precision that a Linux-based OS cannot reliably guarantee — a deliberate separation of concerns that reflects real embedded system design principles.

---

## Hardware Modifications

The original Traxxas transmitter/receiver chain was physically removed and replaced with a custom electronics stack:

**Stock control path:**
```
RF Transmitter → RC Receiver → ESC / Steering Servo
```

**Modified control path:**
```
Raspberry Pi → Arduino → ESC / Steering Servo
```

This required hands-on work across power delivery, PWM signal compatibility, motor driver interfacing, and mechanical integration — not just software.

---

## Features

### Computer Vision — Visual Target Tracking (OpenCV)

- Captures live camera frames on the Raspberry Pi
- Converts frames to HSV color space for robust color segmentation
- Isolates a target green object using a tuned HSV threshold range
- Computes horizontal offset of the detected object from the frame center
- Drives proportional steering correction in real time

This is a closed-loop visual tracking system: object position in the image directly influences vehicle steering output.

```
Object left of center  → steer left
Object centered        → continue straight
Object right of center → steer right
```

### Voice Control — Offline Speech Recognition (Vosk)

- Runs entirely on-device — no cloud API, no internet dependency
- Low-latency command interpretation using a local Vosk model
- Recognized commands:

```
"forward"   "back"   "left"   "right"   "stop"   "follow me"
```

### Behavioral Modes

| Mode | Trigger | Behavior |
|---|---|---|
| Manual | Voice command | Direct vehicle control via speech |
| Autonomous Follow | `"follow me"` | Vision pipeline takes over; vehicle tracks green target |

The transition between manual and autonomous mode is handled in software as a behavioral state switch — the voice recognizer and vision pipeline share control authority based on the active mode.

---

## Tech Stack

| Component | Technology |
|---|---|
| High-level compute | Raspberry Pi |
| Low-level control | Arduino |
| Computer vision | Python, OpenCV |
| Speech recognition | Vosk (offline) |
| Motor/steering actuation | ESC + PWM servo via Arduino |
| Base platform | Traxxas RC Car (heavily modified) |

---

## Architecture Diagram

```
┌─────────────────────────────────────┐
│           Raspberry Pi              │
│                                     │
│  ┌──────────┐    ┌───────────────┐  │
│  │  Camera  │    │  Microphone   │  │
│  └────┬─────┘    └──────┬────────┘  │
│       │                 │           │
│  ┌────▼─────┐    ┌──────▼────────┐  │
│  │  OpenCV  │    │     Vosk      │  │
│  │ (Vision) │    │   (Speech)    │  │
│  └────┬─────┘    └──────┬────────┘  │
│       │                 │           │
│  ┌────▼─────────────────▼────────┐  │
│  │      Behavioral Controller    │  │
│  │  (Manual Mode / Follow Mode)  │  │
│  └───────────────┬───────────────┘  │
└──────────────────┼──────────────────┘
                   │ Serial Commands
┌──────────────────▼──────────────────┐
│              Arduino                │
│                                     │
│  ┌───────────────┐  ┌────────────┐  │
│  │      ESC      │  │  Steering  │  │
│  │  (Throttle)   │  │   Servo    │  │
│  └───────┬───────┘  └─────┬──────┘  │
└──────────┼────────────────┼─────────┘
           │                │
      Drive Motors     Front Wheels
```

---

## What This Project Demonstrates

- **Distributed embedded architecture** — partitioned processing between a Linux SBC and a real-time microcontroller
- **Hardware integration** — physical modification of a commercial platform; PWM signal control of ESC and servo
- **Closed-loop visual control** — image-space error used as a real-time steering feedback signal
- **Offline ML inference** — on-device speech recognition with no cloud dependency
- **Multi-modal behavioral switching** — coordinated handoff between voice-driven and vision-driven control modes
