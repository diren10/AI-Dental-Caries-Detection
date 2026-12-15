
from pathlib import Path

source = Path("dataset/Dataset 4/clean_dataset")

for split in ["train", "valid", "test"]:
    labels = source / split / "labels"

    converted = 0

    for file in labels.glob("*.txt"):
        new_lines = []

        for line in file.read_text().splitlines():
            parts = line.split()

            if not parts or parts[0] != "0":
                continue

            values = [float(x) for x in parts[1:]]

            if len(values) < 6 or len(values) % 2 != 0:
                continue

            xs = values[0::2]
            ys = values[1::2]

            x_min = min(xs)
            x_max = max(xs)
            y_min = min(ys)
            y_max = max(ys)

            x = (x_min + x_max) / 2
            y = (y_min + y_max) / 2
            w = x_max - x_min
            h = y_max - y_min

            if not (0 <= x_min < x_max <= 1 and
                    0 <= y_min < y_max <= 1):
                continue

            new_lines.append(
                f"0 {x:.6f} {y:.6f} {w:.6f} {h:.6f}"
            )
            converted += 1

        file.write_text("\n".join(new_lines) +
                        ("\n" if new_lines else ""))

    print(f"{split}: {converted} caries boxes")

print("Conversion completed!")
