# Gesture-Controlled Drone Simulator

A real-time drone simulation controlled using hand gestures via computer vision.

---

## Overview

This project demonstrates how computer vision can be used to control an interactive system in real time. Hand gestures captured through a webcam are processed and mapped to movement commands in a drone simulation.

---

## Features

* Real-time hand tracking using MediaPipe
* Gesture recognition for directional control
* Physics-based movement with velocity and friction
* Interactive simulation using Pygame
* Radar-style visualization interface

---

## Tech Stack

* Python
* OpenCV
* MediaPipe
* Pygame
* NumPy

---

## Controls

| Gesture       | Action           |
| ------------- | ---------------- |
| Fist          | Move down (land) |
| One finger    | Move up          |
| Two fingers   | Move left        |
| Three fingers | Move right       |
| Open hand     | Hover            |

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## How It Works

1. The webcam captures live video input
2. MediaPipe detects hand landmarks
3. Finger positions are used to classify gestures
4. Gestures are mapped to movement commands
5. A physics system updates position using velocity and friction
6. The simulation is rendered in real time

---

## Future Improvements

* Full 3D simulation
* Machine learning-based gesture classification
* Enhanced UI with telemetry data
* Integration with real drone hardware

---

## Author

Tiana C
