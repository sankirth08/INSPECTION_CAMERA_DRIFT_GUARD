from pathlib import Path

import torch
import numpy as np

from src.data_loader import load_rgb_image
from src.preprocessing import build_dinov2_transform


def load_dinov2(
    model_name="dinov2_vits14",
    device=None
):

    if device is None:
        device = (
            "cuda" if torch.cuda.is_available()
            else "cpu"
        )

    project_dir = Path(__file__).resolve().parents[1]
    torch.hub.set_dir(
        str(project_dir / ".cache" / "torch" / "hub")
    )

    model = torch.hub.load(
        "facebookresearch/dinov2",
        model_name
    )

    model = model.to(device)

    model.eval()

    return model, device


def extract_embedding(
    image_path,
    model,
    transform,
    device
):

    image = load_rgb_image(image_path)

    tensor = transform(image).unsqueeze(0)

    tensor = tensor.to(device)

    with torch.no_grad():

        features = model(tensor)

    return features.cpu().numpy().astype(np.float32)[0]


def extract_embeddings(
    image_paths,
    model,
    transform,
    device,
    batch_size=4
):

    embeddings = []

    for start in range(0, len(image_paths), batch_size):

        batch_paths = image_paths[
            start:start + batch_size
        ]

        images = [
            transform(load_rgb_image(path))
            for path in batch_paths
        ]

        batch = torch.stack(images).to(device)

        with torch.no_grad():

            features = model(batch)

        embeddings.append(
            features.cpu().numpy().astype(np.float32)
        )

    if not embeddings:
        return np.empty((0, 384), dtype=np.float32)

    return np.concatenate(embeddings, axis=0)