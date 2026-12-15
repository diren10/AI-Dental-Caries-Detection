
from pathlib import Path
from PIL import Image
import imagehash

dataset = Path("dataset/Dataset 4/clean_dataset")
images = []

# Calculate perceptual hashes
for split in ["train", "valid", "test"]:
    folder = dataset / split / "images"

    for file in folder.iterdir():
        if file.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
            continue

        try:
            with Image.open(file) as img:
                image_hash = imagehash.phash(img)

            images.append((split, file, image_hash))

        except Exception as error:
            print("Could not read:", file, error)

print("Images checked:", len(images))

# Compare images from different splits only
matches = []

for i in range(len(images)):
    split1, file1, hash1 = images[i]

    for j in range(i + 1, len(images)):
        split2, file2, hash2 = images[j]

        if split1 == split2:
            continue

        distance = hash1 - hash2

        if distance <= 5:
            matches.append((split1, file1, split2, file2, distance))

print("Potential near-duplicate pairs:", len(matches))

# Save results
report = Path("final_near_duplicates.txt")

with report.open("w") as output:
    for split1, file1, split2, file2, distance in matches:
        output.write(
            f"{split1}: {file1}\n"
            f"{split2}: {file2}\n"
            f"Distance: {distance}\n\n"
        )

print("Report saved to:", report)
