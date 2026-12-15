
import csv
import shutil
from pathlib import Path

PROJECT = Path.cwd().resolve()
PREVIEW = PROJECT / "duplicate_removal_preview.csv"
QUARANTINE = PROJECT / "dataset_backups" / "quarantined_duplicates"

with PREVIEW.open(newline="") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 55, "Expected 55 removal records"

moves = []
for row in rows:
    for column in ("Image to remove", "Label to remove"):
        source = (PROJECT / row[column]).resolve()
        assert source.is_relative_to(PROJECT), "Unsafe source path"
        assert source.is_file(), f"Missing file: {source}"

        destination = QUARANTINE / source.relative_to(PROJECT)
        assert not destination.exists(), f"Destination exists: {destination}"
        moves.append((source, destination))

assert len(set(src for src, _ in moves)) == len(moves), \
    "Duplicate file paths found"

print(f"Ready to quarantine {len(rows)} images and labels.")

for source, destination in moves:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(destination))

print("Quarantine complete.")
print(f"Files moved: {len(moves)}")
print(f"Location: {QUARANTINE}")
