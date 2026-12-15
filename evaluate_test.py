from ultralytics import YOLO
from pathlib import Path

model = YOLO(
    "runs/detect/caries_extended_training/weights/best.pt"
)

model.val(
    data=str(Path("dataset/Dataset 4/clean_dataset/data.yaml").resolve()),
    split="test",
    imgsz=640,
    batch=8,
    device="mps",
    plots=True,
    project=str(Path("runs/detect").resolve()),
    name="caries_test_evaluation"
)