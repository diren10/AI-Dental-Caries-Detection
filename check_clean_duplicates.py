
from pathlib import Path
import hashlib

dataset = Path("dataset/Dataset 4/clean_dataset")

seen = {}
cross_split = []

for split in ["train", "valid", "test"]:
    folder = dataset / split / "images"

    for image in folder.iterdir():
        if image.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
            continue

        image_hash = hashlib.sha256(image.read_bytes()).hexdigest()

        if image_hash in seen:
            old_split, old_image = seen[image_hash]

            if old_split != split:
                cross_split.append(
                    (old_split, old_image, split, image.name)
                )
        else:
            seen[image_hash] = (split, image.name)

print("Cross-split exact duplicates:", len(cross_split))

for item in cross_split[:10]:
    print(item)
