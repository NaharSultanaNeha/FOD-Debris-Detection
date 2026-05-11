# FOD Industrial Safety - Debris Detection

## 🚀 Project Overview
This project uses **YOLOv8** to detect **Foreign Object Debris (FOD)** on industrial floors. Developed as a safety solution for manufacturing environments (e.g., Audi factory floors), the model identifies hazardous metallic objects like Allen keys.

## 📊 Performance
- **Model:** YOLOv8n (Nano)
- **Epochs:** 100
- **mAP50:** 0.995 (99.5% Accuracy)
- **Environment:** Apple M1

## 📸 Visual Proof
![Detection Result](runs/detect/predict-4/IMG_6023_JPG.rf.bc88b689a4406c78c685e9df753db8a8.jpg)

## 🛠️ How to Run
```bash
pip install -r requirements.txt
yolo task=detect mode=predict model=runs/detect/train-3/weights/best.pt source=your_image.jpg save=True