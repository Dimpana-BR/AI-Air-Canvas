# 🎨 AI Air Canvas using Hand Gesture Recognition

## 📌 Project Overview
AI Air Canvas is a Computer Vision–based application that allows users to **draw in the air using hand gestures** without touching the screen.  
The project uses a webcam and AI-based hand tracking to convert **finger movements into digital drawings**.

This project demonstrates practical usage of:
- Computer Vision
- Hand Gesture Recognition
- Real-time AI processing
- Interactive UI logic

---

## 🧠 How It Works
1. Webcam captures live video frames.
2. MediaPipe detects the hand and identifies 21 hand landmarks.
3. The **index finger tip (landmark 8)** is tracked.
4. Finger movement is converted into drawing strokes on a virtual canvas.
5. Different gestures control drawing, color selection, erasing, and clearing.

---

## ✋ Gesture Controls

| Gesture | Action |
|------|------|
| ☝️ Index finger | Draw on canvas |
| ✌️ Index + Middle finger | Select color |
| ✊ Fist | Clear canvas |
| ERASER button | Erase drawing |
| `q` key | Exit application |

---

## 🎨 Features
- Real-time air drawing
- Multiple color selection
- Eraser tool
- Clear screen gesture
- Smooth and responsive drawing
- No internet or backend required

---

## 🛠️ Technologies Used
- **Python 3.10**
- **OpenCV**
- **MediaPipe**
- **NumPy**

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies
```bash
pip install opencv-python mediapipe numpy
