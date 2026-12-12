from pathlib import Path
import numpy as np


def validate_reference_embeddings(embedding_path):

    embedding_path = Path(embedding_path)

    if not embedding_path.exists():
        raise FileNotFoundError(embedding_path)

    embeddings = np.load(embedding_path)

    if embeddings.ndim != 2:
        raise ValueError("Embeddings must be a 2D array.")

    if len(embeddings) == 0:
        raise ValueError("No reference embeddings found.")

    print("Reference embeddings loaded:", embeddings.shape)

    return embeddings


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parents[1]

    embedding_path = (
        project_dir / "artifacts" / "reference_embeddings.npy"
    )

    embeddings = validate_reference_embeddings(embedding_path)

    print("Reference embedding validation completed.")