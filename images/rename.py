from pathlib import Path
from PIL import Image

input_folder = Path(".")          # যে ফোল্ডারে ছবিগুলো আছে
output_folder = Path("output")    # নতুন সেভ হওয়া ছবির ফোল্ডার
prefix = "emi"                    # কোলাজের ছবির জন্য "collage" লিখে দিও
output_folder.mkdir(exist_ok=True)

valid_ext = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
files = sorted([f for f in input_folder.iterdir() if f.suffix.lower() in valid_ext])

for i, file in enumerate(files, start=1):
    with Image.open(file) as img:
        rgb_img = img.convert("RGB")
        new_name = output_folder / f"{prefix}-{i:02d}.webp"
        rgb_img.save(new_name, "WEBP", quality=85)
        print(f"Saved: {new_name}")