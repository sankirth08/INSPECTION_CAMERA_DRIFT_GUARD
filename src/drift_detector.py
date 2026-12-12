from pathlib import Path
import numpy as np

from sklearn.neighbors import NearestNeighbors

from src.data_loader import find_images
from src.embedding_extractor import (
    load_dinov2,
    extract_embeddings
)
from src.preprocessing import build_dinov2_transform


def score_embeddings(
    reference_embeddings,
    query_embeddings
):

    reference_embeddings = np.asarray(reference_embeddings, dtype=np.float32)
    query_embeddings = np.asarray(query_embeddings, dtype=np.float32)

    if reference_embeddings.ndim == 0 or query_embeddings.ndim == 0:
        raise ValueError("Embeddings must have at least one dimension.")
    if reference_embeddings.size == 0 or query_embeddings.size == 0:
        raise ValueError("Reference and query embeddings must not be empty.")

    if reference_embeddings.ndim == 1:
        reference_embeddings = reference_embeddings.reshape(1, -1)
    else:
        reference_embeddings = reference_embeddings.reshape(
            reference_embeddings.shape[0], -1
        )

    if query_embeddings.ndim == 1:
        query_embeddings = query_embeddings.reshape(1, -1)
    else:
        query_embeddings = query_embeddings.reshape(
            query_embeddings.shape[0], -1
        )

    if (
        reference_embeddings.shape[0] == 0
        or reference_embeddings.shape[1] == 0
        or query_embeddings.shape[0] == 0
        or query_embeddings.shape[1] == 0
    ):
        raise ValueError("Reference and query embeddings must not be empty.")
    if (
        not np.isfinite(reference_embeddings).all()
        or not np.isfinite(query_embeddings).all()
    ):
        raise ValueError("Embeddings must contain only finite values.")

    if reference_embeddings.shape[1] != query_embeddings.shape[1]:
        raise ValueError("Embedding dimensions do not match.")

    model = NearestNeighbors(
        n_neighbors=1,
        metric="euclidean"
    )

    model.fit(reference_embeddings)

    distances, _ = model.kneighbors(query_embeddings)

    return distances[:, 0]


def score_drift_folder(
    drift_dir,
    reference_path,
    output_path,
    model_name="dinov2_vits14",
    image_size=224,
    batch_size=4
):

    image_paths = find_images(drift_dir)

    if not image_paths:
        raise ValueError("No drift images found.")

    reference_embeddings = np.load(
        reference_path
    ).astype(np.float32)

    model, device = load_dinov2(model_name)

    transform = build_dinov2_transform(image_size)

    drift_embeddings = extract_embeddings(
        image_paths,
        model,
        transform,
        device,
        batch_size
    )

    scores = score_embeddings(
        reference_embeddings,
        drift_embeddings
    )

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    np.save(output_path, scores)

    print("Drift scores saved:", scores.shape)

    return image_paths, drift_embeddings, scores