# Gesture-Controlled Virtual Mouse

Touchless real-time cursor control system powered by computer vision and hand-landmark tracking. Built using Python, OpenCV, MediaPipe, and PyAutoGUI.

## Features
- **Smooth Cursor Tracking:** Maps index fingertip coordinates to screen resolution with exponential smoothing to eliminate jitter.
- **Non-Blocking Pinch Click:** Triggers a left-click when the index and middle fingertips pinch together, using a non-blocking cooldown timer to keep the video stream fluid.
- **Active Control Zone:** Visual bounding margin ensures effortless reach to all screen corners.

## Setup & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/zozmohamed19/gesture-virtual-mouse.git](https://github.com/zozmohamed19/gesture-virtual-mouse.git)
   cd gesture-virtual-mouse