# Gesture-Controlled Drone System
 
A real-time human-machine interface that translates 3D hand motion into aerial drone navigation commands. The system progressed through two phases — a Unity-based simulation for algorithm validation, then live deployment on a physical DJI Tello drone — using Vicon motion capture, MATLAB, and a cloud relay architecture to bridge hardware, software, and network constraints.
 
---
 
## System Overview
 
The control pipeline converts raw spatial tracking data into drone movement commands across a distributed, multi-layer architecture:
 
```
Vicon Cameras → MATLAB → Firebase (cloud relay) → Laptop → DJI Tello
```
 
Each layer has a distinct role, and the system was designed so that the same gesture interpretation logic that ran in simulation could be transferred directly to physical drone control.
 
---
 
## Hardware & Software Stack
 
| Component | Technology | Role |
|---|---|---|
| Motion tracking | Vicon motion-capture system | Sub-millimeter 3D glove tracking |
| Gesture processing | MATLAB + Vicon SDK | Coordinate extraction, gesture interpretation, command generation |
| Simulation environment | Unity (C#) | Virtual drone validation prior to hardware deployment |
| Cloud relay | Firebase Realtime Database | Decoupled communication bridge |
| Physical drone | DJI Tello | Target aerial platform |
| Control interface | Motion-capture glove w/ reflective markers | Physical input device |
 
---
 
## Phase 1 — Virtual Simulation (Unity)
 
Before any hardware was involved, the full control architecture was validated in a Unity simulation environment.
 
**Why simulation first:**  
Testing gesture-to-command mappings on a physical drone without validation risks hardware crashes and makes debugging harder — too many variables change simultaneously. Simulation isolates the software logic.
 
**How it worked:**
- Unity scene contained a virtual drone model with simulated physics
- MATLAB streamed live processed coordinate data over the network to Unity
- C# scripts interpreted incoming motion values and updated drone position and orientation in real time
- Control mappings were tuned iteratively until response felt natural
This phase mirrors how aerospace and robotics teams validate control algorithms in simulation before committing to hardware — and it's what made the hardware deployment go smoothly.
 
---
 
## Phase 2 — Physical Drone Deployment
 
After simulation validation, the architecture was adapted to control a real DJI Tello drone. This introduced hardware reliability, wireless latency, and network constraints that simulation doesn't expose.
 
### The Network Problem
 
The university network security policies blocked direct communication between the Vicon/MATLAB system and the Tello drone. Standard Wi-Fi command routing was either restricted or unreliable across devices on the campus network.
 
This is a realistic systems engineering problem — algorithms failing not because the logic is wrong, but because infrastructure constraints break the communication pipeline.
 
### The Firebase Workaround
 
Rather than abandoning the architecture, the communication pipeline was redesigned using Firebase as a cloud-based relay:
 
```
[Original — blocked]
MATLAB ──────────────────────────────────────→ Tello Drone
                  ✗ university network
 
[Redesigned — working]
MATLAB → Firebase (cloud) → Personal Laptop → Tello Drone
            ↑                      ↑
     neutral relay          local control bridge
```
 
**Why this worked:**
- MATLAB could freely write processed gesture data to Firebase regardless of campus network restrictions
- A personal laptop independently polled Firebase for live updates
- The laptop translated gesture data into Tello SDK commands and communicated with the drone directly over local Wi-Fi
- Campus network routing was bypassed entirely by decoupling the pipeline through the cloud
---
 
## Gesture-to-Command Mapping
 
The MATLAB processing layer interpreted glove motion trajectories and mapped them to directional drone commands:
 
| Gesture | Drone Command |
|---|---|
| Hand moves left / right | Lateral yaw |
| Hand rises / lowers | Ascend / descend |
| Hand moves forward / back | Forward / reverse velocity |
 
The mapping logic ran continuously at a rate fast enough to feel responsive — balancing update frequency, smoothing/filtering, and round-trip network latency across all layers of the pipeline.
 
---
 
## Architecture Diagram
 
```
┌─────────────────────────────────┐
│        Vicon Camera Array       │
│   (IR reflective marker track)  │
└──────────────┬──────────────────┘
               │ 3D coordinate stream
               │ (sub-mm precision, low latency)
┌──────────────▼──────────────────┐
│             MATLAB              │
│                                 │
│  - Vicon SDK connection         │
│  - Live coordinate extraction   │
│  - Gesture interpretation       │
│  - Command generation           │
└──────┬────────────────┬─────────┘
       │                │
  [Phase 1]        [Phase 2]
       │                │
┌──────▼──────┐  ┌──────▼──────────────┐
│    Unity    │  │  Firebase Realtime  │
│ Simulation  │  │     Database        │
│   (C#)      │  │  (cloud relay)      │
│             │  └──────┬──────────────┘
│ Virtual     │         │
│ drone model │  ┌──────▼──────────────┐
│ + physics   │  │   Personal Laptop   │
└─────────────┘  │                     │
                 │  - Firebase polling │
                 │  - Tello SDK cmds   │
                 └──────┬──────────────┘
                        │ Wi-Fi (local)
                 ┌──────▼──────────────┐
                 │    DJI Tello Drone  │
                 └─────────────────────┘
```
 
---
 
## What This Project Demonstrates
 
- **Real-time systems design** — continuous data pipeline from sensor to actuator with latency constraints at every layer
- **Simulation-first engineering** — hardware deployment preceded by full virtual validation, not the other way around
- **Distributed architecture** — processing, relay, and control functions intentionally separated across multiple systems
- **Infrastructure problem-solving** — network constraints diagnosed and bypassed through architectural redesign rather than workarounds at the application layer
- **Multi-technology integration** — Vicon SDK, MATLAB, Unity/C#, Firebase, and DJI Tello SDK all operating as a single coherent system
- **Human-machine interface design** — translating continuous human spatial motion into discrete real-time vehicle commands
