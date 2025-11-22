# 🤖 Real-Time Object Detection (YOLOv8)

This project implements a high-performance, real-time object detection system using **YOLOv8** and **OpenCV**. It is specifically optimized to run smoothly on **macOS** (Apple Silicon/Intel) by utilizing CPU-based inference to prevent GPU conflicts.


## ✨ Features
* **Advanced AI:** Powered by the state-of-the-art YOLOv8 Nano model.
* **Real-Time Performance:** Detects 80+ object classes (Person, Car, Laptop, etc.) instantly.
* **macOS Optimized:** Solves common `CAP_AVFOUNDATION` and GPU crash issues on Mac devices.
* **Robust Error Handling:** Includes an auto-retry mechanism for camera initialization.

## 🛠️ Tech Stack
* Python 3.x
* Ultralytics YOLOv8
* OpenCV