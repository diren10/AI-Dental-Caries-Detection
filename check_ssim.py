import pandas as pd
from PIL import Image
import numpy as np
from skimage.metrics import structural_similarity as ssim

df = pd.read_csv("remaining_duplicate_review.csv")
df = df[df["Review Status"] == "Uncertain"].copy()

def load_image(path):
    return np.array(
        Image.open(path).convert("L").resize((512, 512))
    )

scores = []

for _, row in df.iterrows():
    img1 = load_image(row["Image 1"])
    img2 = load_image(row["Image 2"])

    score = ssim(img1, img2, data_range=255)
    scores.append(score)

df["SSIM Score"] = scores
df = df.sort_values("SSIM Score", ascending=False)

df.to_csv("ssim_review_results.csv", index=False)

print("Pairs checked:", len(df))
print(df["SSIM Score"].describe())
print("Results saved to ssim_review_results.csv")