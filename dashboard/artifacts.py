import json
import math
from pathlib import Path

import numpy as np

PROJECT_DIR = Path(__file__).resolve().parents[1]
ARTIFACT_DIR = PROJECT_DIR / "artifacts"
METRICS_DIR = PROJECT_DIR / "outputs" / "metrics"
FIGURES_DIR = PROJECT_DIR / "outputs" / "figures"
REFERENCE_EMBEDDINGS_PATH = ARTIFACT_DIR / "reference_embeddings.npy"
THRESHOLD_PATH = ARTIFACT_DIR / "drift_threshold.json"


def load_threshold():
    with THRESHOLD_PATH.open("r", encoding="utf-8") as file:
        data = json.load(file)

    value = data["threshold"] if isinstance(data, dict) else data
    threshold = float(value)

    if not math.isfinite(threshold) or threshold < 0:
        raise ValueError("Drift threshold must be a finite non-negative number.")

    return threshold


def load_scores(path):
    scores = np.load(path, allow_pickle=False)

    if scores.ndim != 1:
        raise ValueError(f"Expected a one-dimensional score array: {path}")
    if not np.issubdtype(scores.dtype, np.number):
        raise ValueError(f"Scores must be numeric: {path}")
    if not np.isfinite(scores).all() or np.any(scores < 0):
        raise ValueError(f"Scores must be finite and non-negative: {path}")

    return scores


def load_reference_count():
    embeddings = np.load(
        REFERENCE_EMBEDDINGS_PATH,
        mmap_mode="r",
        allow_pickle=False
    )

    if embeddings.ndim != 2 or embeddings.shape[1] != 384:
        raise ValueError(
            "Reference embeddings must have shape (image_count, 384) "
            "for the configured DINOv2 ViT-S/14 model."
        )
    if not np.isfinite(embeddings).all():
        raise ValueError("Reference embeddings contain non-finite values.")

    return int(embeddings.shape[0])


def load_evaluation_metrics():
    candidates = (
        METRICS_DIR / "evaluation_summary.json",
        METRICS_DIR / "evaluation_metrics.json"
    )

    for path in candidates:
        if path.exists():
            with path.open("r", encoding="utf-8") as file:
                metrics = json.load(file)

            if not isinstance(metrics, dict):
                raise ValueError(f"Evaluation metrics must be a JSON object: {path}")

            return path, metrics

    raise FileNotFoundError(
        "No evaluation_summary.json or evaluation_metrics.json was found."
    )
