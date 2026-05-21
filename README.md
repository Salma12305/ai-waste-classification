# AI Recyclable Material Classification

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLOv8-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)

A computer vision project that classifies recyclable materials (bottles, cans, canisters, cardboard, detergent) using multiple deep learning architectures — including a custom CNN, MobileNetV2, EfficientNetB0, and YOLOv8.

---

## Project Structure

```
codes/
├── CNN.ipynb               # Baseline CNN model
├── mobilenetv2.ipynb       # Transfer learning with MobileNetV2
├── Efficientb0.ipynb       # Transfer learning with EfficientNetB0
├── YOLO.ipynb              # Object detection with YOLOv8
├── data_analysis.ipynb     # Dataset EDA and class distribution
├── test.ipynb              # Model evaluation and testing
├── bonus(1st point).ipynb  # Bonus experiments
├── bonus(2nd point).ipynb  # Bonus experiments
├── 2.py / 3.py             # Utility scripts
images/                     # Training visualizations and confusion matrices
```

---

## Models Compared

| Model | Type | Notes |
|---|---|---|
| Baseline CNN | Custom architecture | Trained from scratch |
| MobileNetV2 | Transfer Learning | Lightweight, mobile-optimized |
| EfficientNetB0 | Transfer Learning | State-of-the-art efficiency |
| YOLOv8 | Object Detection | Real-time detection & classification |

---

## Dataset

The dataset contains 6 recyclable material categories:
- Bottles
- Cans
- Canisters
- Cardboard
- Detergent containers

Data augmentation techniques (rotation, flipping, zoom) were applied to address class imbalance.

---

## Key Techniques

- **Data Augmentation** — to improve generalization on imbalanced classes
- **Transfer Learning** — pretrained ImageNet weights fine-tuned for recycling classification
- **Early Stopping & Learning Rate Scheduling** — to prevent overfitting
- **Confusion Matrix Analysis** — per-class performance evaluation

---

## Requirements

```bash
pip install tensorflow keras ultralytics numpy pandas matplotlib seaborn scikit-learn opencv-python
```

---

## Results

Training curves, confusion matrices, and per-model comparisons are available in the `images/` folder. Refer to individual notebooks for detailed metrics.
