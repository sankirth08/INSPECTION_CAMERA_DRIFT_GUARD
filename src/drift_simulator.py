from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter
import random

from src.data_loader import find_images


def simulate_drift(
    input_dir,
    output_dir,
    seed=42
):

    random.seed(seed)

    input_dir = Path(input_dir)

    output_dir = Path(output_dir)

    effects = [
        "blur",
        "dim",
        "recolour",
        "tilt"
    ]

    for effect in effects:

        (output_dir / effect).mkdir(
            parents=True,
            exist_ok=True
        )

    image_paths = find_images(input_dir)

    for image_path in image_paths:

        image = Image.open(image_path).convert("RGB")

        blur = image.filter(
            ImageFilter.GaussianBlur(radius=2)
        )

        blur.save(
            output_dir / "blur" / image_path.name
        )

        dim = ImageEnhance.Brightness(
            image
        ).enhance(0.55)

        dim.save(
            output_dir / "dim" / image_path.name
        )

        recolour = ImageEnhance.Color(
            image
        ).enhance(0.35)

        recolour.save(
            output_dir / "recolour" / image_path.name
        )

        tilt = image.rotate(
            random.uniform(-8, 8),
            resample=Image.Resampling.BILINEAR
        )

        tilt.save(
            output_dir / "tilt" / image_path.name
        )

    print("Drift simulation completed.")

    return len(image_paths)


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parents[1]

    input_dir = project_dir / "data" / "reference"

    output_dir = project_dir / "data" / "drift"

    total = simulate_drift(input_dir, output_dir)

    print("Processed images:", total)