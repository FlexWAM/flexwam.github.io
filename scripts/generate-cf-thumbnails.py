"""Generate small CF task-selector images without modifying the full-size views.

Run after changing a task-selector source image: python scripts/generate-cf-thumbnails.py
Requires Pillow. Output stays at its original aspect ratio and supports 4x DPR.
"""
from pathlib import Path
from PIL import Image

source = Path(__file__).resolve().parents[1] / "public/images/counterfactual"
target = source / "thumbnails"
target.mkdir(exist_ok=True)
names = ["global", "zipping-global", "cable-side", "conveyor-global", "peg-round-wrist"]
for name in names:
    with Image.open(source / f"{name}.webp") as image:
        image.thumbnail((224, 168), Image.Resampling.LANCZOS)
        image.save(target / f"{name}.webp", lossless=True, method=6)
    print(target / f"{name}.webp")
