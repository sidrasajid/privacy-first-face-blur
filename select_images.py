
from pathlib import Path
import random
import shutil

# Original extracted images
source_dir = Path("dataset/extracted/WIDER_val/images")

# Destination for selected images
destination_dir = Path("dataset/images")

# Supported image formats
extensions = {".jpg", ".jpeg", ".png"}

# Find all available images
all_images = [
    file for file in source_dir.rglob("*")
    if file.is_file() and file.suffix.lower() in extensions
]

# Ensure the expected dataset is available
if len(all_images) < 100:
    raise ValueError("Less than 100 images found!")

# Use a fixed seed so selection is reproducible
random.seed(42)

# Select exactly 100 images
selected_images = random.sample(all_images, 100)

# Create destination folder
destination_dir.mkdir(parents=True, exist_ok=True)

# Copy images with category names in filenames
for index, image_path in enumerate(selected_images, start=1):
    category = image_path.parent.name
    new_name = f"{index:03d}_{category}_{image_path.name}"

    shutil.copy2(
        image_path,
        destination_dir / new_name
    )

print("Dataset selection completed!")
print(f"Total available images: {len(all_images)}")
print(f"Selected images: {len(selected_images)}")
print(f"Destination: {destination_dir.resolve()}")
