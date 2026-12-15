
from pathlib import Path
import csv
import shutil

# Dataset locations
source = Path("dataset/Dataset 4/resnet50_dataset")
destination = Path("dataset/Dataset 4/clean_dataset")
report = Path("duplicate_review_report.csv")

splits = ["train", "valid", "test"]
priority = {"train": 0, "valid": 1, "test": 2}

# Read suspected duplicate groups
groups = {}

with report.open(newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        group = row["Group"]
        split = row["Split"]
        name = row["Image"]

        if split in splits:
            groups.setdefault(group, []).append((split, name))

# Keep one image from each suspected duplicate group
skip = set()

for group, images in groups.items():
    images.sort(key=lambda item: priority[item[0]])

    for split, name in images[1:]:
        skip.add((split, name))

# Create a new dataset
if destination.exists():
    raise SystemExit(
        "Clean dataset already exists. Check it before running again."
    )

for split in splits:
    (destination / split / "images").mkdir(
        parents=True, exist_ok=True
    )
    (destination / split / "labels").mkdir(
        parents=True, exist_ok=True
    )

copied = 0
skipped = 0
missing_labels = 0

for split in splits:
    image_folder = source / split / "images"
    label_folder = source / split / "labels"

    for image in image_folder.iterdir():
        if image.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
            continue

        if (split, image.name) in skip:
            skipped += 1
            continue

        label = label_folder / (image.stem + ".txt")

        if not label.exists():
            missing_labels += 1
            continue

        shutil.copy2(
            image, destination / split / "images" / image.name
        )

        shutil.copy2(
            label, destination / split / "labels" / label.name
        )

        copied += 1

print("Dataset preparation completed!")
print("Images copied:", copied)
print("Suspected duplicates skipped:", skipped)
print("Images without labels skipped:", missing_labels)
print("Clean dataset saved to:", destination)
