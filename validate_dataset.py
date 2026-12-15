
from pathlib import Path

dataset = Path("dataset/Dataset 4/clean_dataset")

total_boxes = 0
invalid_boxes = 0

for split in ["train", "valid", "test"]:
    labels = dataset / split / "labels"

    split_boxes = 0
    split_invalid = 0

    for file in labels.glob("*.txt"):
        for line in file.read_text().splitlines():
            parts = line.split()

            if len(parts) != 5:
                split_invalid += 1
                continue

            try:
                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])

                valid = (
                    class_id == 0
                    and 0 <= x <= 1
                    and 0 <= y <= 1
                    and 0 < w <= 1
                    and 0 < h <= 1
                    and x - w / 2 >= -0.000001
                    and x + w / 2 <= 1.000001
                    and y - h / 2 >= -0.000001
                    and y + h / 2 <= 1.000001
                )

                if valid:
                    split_boxes += 1
                else:
                    split_invalid += 1

            except ValueError:
                split_invalid += 1

    total_boxes += split_boxes
    invalid_boxes += split_invalid

    print(f"{split}: {split_boxes} valid boxes, "
          f"{split_invalid} invalid boxes")

print(f"\nTotal valid boxes: {total_boxes}")
print(f"Total invalid boxes: {invalid_boxes}")
