# AI-Based Single-Person Face Recognition with Robot Response

## 1. Project Overview

This project enables a Yanshee humanoid robot to recognize one designated target person in real time using a camera and respond with a robot wave and voice greeting.

The system performs:

- Real-time camera capture
- Face detection
- Identity classification (Target vs Unknown)
- Robot motion and voice response

This demonstrates AI perception integrated with physical robot interaction.

---

## 2. System Architecture

Camera  
→ Face Detection  
→ Face Signature Extraction  
→ Similarity Comparison  
→ TARGET / UNKNOWN Decision  
→ Robot Wave + Voice Response  

Technologies used:

- OpenCV for face detection
- Histogram-based similarity comparison
- Threshold + multi-frame validation
- YanAPI for robot control

---

## 3. Features

- Real-time face detection
- Single-person registration (press `r`)
- Target vs Unknown classification
- Consecutive-frame validation (HIT_N)
- Cooldown mechanism to prevent repeated triggers
- Robot wave motion
- Robot voice greeting
- Clear target (press `c`)
- Exit safely (press `q`)

---

## 4. Installation

### Requirements

- Python 3.10
- OpenCV
- NumPy
- YanAPI SDK
- Yanshee robot connected to same local network

### Install dependencies

pip install opencv-python numpy

(YanAPI should be provided by the course SDK.)

---

## 5. Configuration

Open `final_project_app.py` and set your robot IP:

ROBOT_IP = "xxx.xxx.x.xxx"

Replace with your Yanshee robot's IP address.

---

## 6. How to Run

python final_project_app.py

### Controls

r = Register current face as target  
c = Clear registered target  
q = Quit program  

---

## 7. AI Logic Explanation

Face Detection  
OpenCV Haar Cascade is used to detect the face region.

Face Signature  
Each detected face is converted into a normalized grayscale histogram (64 bins).

Similarity Comparison  
Similarity is calculated using histogram correlation.

If:
- Similarity ≥ THRESHOLD
- AND satisfied for HIT_N consecutive frames

Then → Classified as TARGET  
Otherwise → Classified as UNKNOWN

Stability Mechanisms:

- HIT_N prevents flickering
- Cooldown prevents repeated greeting

---

## 8. Project Scope

In Scope:
- Real-time single-person recognition
- Robot wave action
- Robot voice greeting
- Stable trigger logic

Out of Scope:
- Multi-person recognition
- Large-scale face database
- Anti-spoof liveness detection

---

## 9. Demo Scenario

1. Launch the program
2. Stand in front of the camera
3. Press `r` to register as target
4. Leave the frame
5. Return to the frame
6. Robot waves and greets
7. Unknown person triggers no action

---

## 10. Future Improvements

- Replace histogram method with deep learning embedding
- Support multi-person recognition
- Add liveness detection
- Improve robustness under lighting variation

---

## 11. Author

Xiao Yang
HMD101 – Humanoid Robot in Action  
Final Project
