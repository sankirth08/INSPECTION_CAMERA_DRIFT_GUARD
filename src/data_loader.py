from pathlib import Path
from PIL import Image

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"
}


def find_images(folder):
    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    return sorted([
        path for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    ])


def load_rgb_image(image_path):
    if isinstance(image_path, Image.Image):
        return image_path.convert("RGB")

    with Image.open(image_path) as image:
        return image.convert("RGB")


def count_images(folder):
    return len(find_images(folder))


def count_images_by_folder(root):
    root = Path(root)
    result = {}

    for folder in sorted(root.iterdir()):
        if folder.is_dir():
            result[folder.name] = count_images(folder)

    return result