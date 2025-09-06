# ✋ Hand Gesture Volume Control

A Python project that lets you **control your system volume** using **hand gestures** via your webcam.  
It uses **OpenCV** for video processing, **MediaPipe** for hand tracking, and **PyCaw** to control system audio.  

---

## 📌 Features
- Detects **thumb and index finger** using your webcam.  
- Adjusts system volume by measuring the **distance between the fingers**.  
- **Smooth volume bar overlay** displayed on screen.  
- Works in real-time with low latency.  
- Press **Q** to quit the program.  

---

## 🛠️ Requirements

Install dependencies:

```bash
pip install opencv-python mediapipe pycaw comtypes numpy
