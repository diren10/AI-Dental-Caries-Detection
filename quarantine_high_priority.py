import csv
import shutil
from pathlib import Path

dataset = Path("dataset/Dataset 4/clean_dataset").resolve()
quarantine = Path("dataset/Dataset 4/quarantined_duplicates").resolve()

with open("high_priority_removal_preview.csv", newline="") as f:
    rows = list(csv.DictReader(f))

moves = []

for row in rows:
    for column in ["Image to remove", "Label to remove"]:
        source = Path(row[column]).resolve()
        destination = quarantine / source.relative_to(dataset)

        if not source.is_file():
            raise FileNotFoundError(source)

        if destination.exists():
            raise FileExistsError(destination)

        moves.append((source, destination))

for source, destination in moves:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(destination))

print("Images moved:", len(rows))
print("Labels moved:", len(rows))
print("Total files moved:", len(moves))
print("Quarantine folder:", quarantine)
print("No files permanently deleted.")