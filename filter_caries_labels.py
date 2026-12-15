
from pathlib import Path
import shutil

source = Path("dataset/Dataset 4/resnet50_dataset_backup")
destination = Path("dataset/Dataset 4/clean_dataset")

for split in ["train", "valid", "test"]:
    src = source / split / "labels"
    dst = destination / split / "labels"
    if not src.is_dir() or not dst.is_dir():
        raise FileNotFoundError(f"Missing folder: {src} or {dst}")
    for file in src.glob("*.txt"):
        if (dst / file.name).exists():
            shutil.copy2(file, dst / file.name)

print("Original labels restored!")
