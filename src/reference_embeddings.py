from pathlib import Path
import numpy as np

from src.data_loader import find_images
from src.embedding_extractor import (
    load_dinov2,
    extract_embeddings
)
from src.preprocessing import build_dinov2_transform


def create_reference_embeddings(
    image_dir,
    output_path,
    model_name="dinov2_vits14",
    image_size=224,
    batch_size=4
):

    image_paths = find_images(image_dir)

    if not image_paths:
        raise ValueError("No reference images found.")

    model, device = load_dinov2(model_name)

    transform = build_dinov2_transform(image_size)

    embeddings = extract_embeddings(
        image_paths,
        model,
        transform,
        device,
        batch_size
    )

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    np.save(output_path, embeddings)

    print("Reference embeddings saved:", embeddings.shape)

    return embeddings