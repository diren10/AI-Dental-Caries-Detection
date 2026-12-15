from ultralytics import YOLO
from pathlib import Path

model = YOLO("yolov8n.pt")

model.train(
    data=str(Path("dataset/Dataset 4/clean_dataset/data.yaml").resolve()),
    epochs=50,
    imgsz=640,
    batch=8,
    device="mps",
    optimizer="auto",
    pretrained=True,
    patience=15,
    project=str(Path("runs/detect").resolve()),
    name="caries_extended_training",
    plots=True
)
