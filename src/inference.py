from pathlib import Path
import json
import math
import numpy as np

from src.embedding_extractor import (
    load_dinov2,
    extract_embedding
)

from src.preprocessing import build_dinov2_transform

from src.drift_detector import score_embeddings

from src.decision_engine import camera_decision


class CameraDriftInference:

    def __init__(
        self,
        reference_path,
        threshold_path,
        model_name="dinov2_vits14"
    ):

        self.reference = np.load(
            reference_path,
            allow_pickle=False
        ).astype(np.float32)

        if self.reference.ndim != 2 or self.reference.shape[1] != 384:
            raise ValueError(
                "Reference embeddings must have shape (image_count, 384) "
                "for DINOv2 ViT-S/14."
            )
        if len(self.reference) == 0 or not np.isfinite(self.reference).all():
            raise ValueError("Reference embeddings are empty or non-finite.")

        with open(threshold_path, "r") as file:
            threshold_data = json.load(file)

        threshold = (
            threshold_data["threshold"]
            if isinstance(threshold_data, dict)
            else threshold_data
        )
        self.threshold = float(threshold)
        if not math.isfinite(self.threshold) or self.threshold < 0:
            raise ValueError("Drift threshold must be finite and non-negative.")

        self.model, self.device = load_dinov2(
            model_name
        )

        self.transform = build_dinov2_transform()

    def predict(self, image_path):

        embedding = extract_embedding(
            image_path,
            self.model,
            self.transform,
            self.device
        )

        score = score_embeddings(
            self.reference,
            embedding.reshape(1, -1)
        )[0]

        return camera_decision(
            score,
            self.threshold
        )


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parents[1]

    detector = CameraDriftInference(
        project_dir / "artifacts" / "reference_embeddings.npy",
        project_dir / "artifacts" / "drift_threshold.json"
    )

    image_path = project_dir / "data" / "test" / "test_image.png"

    if image_path.exists():

        result = detector.predict(image_path)

        print(result)

    else:

        print("Place a test image inside data/test.")