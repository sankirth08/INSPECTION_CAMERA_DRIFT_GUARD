import numpy as np
from PIL import Image

from src.data_loader import load_rgb_image
from src.drift_detector import score_embeddings
from src.decision_engine import camera_decision


def test_normal_embedding_has_low_drift_score():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [1.0, 1.0],
        [2.0, 2.0]
    ])

    query_embeddings = np.array([
        [0.1, 0.1]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    assert scores[0] < 1.0


def test_drift_embedding_has_high_drift_score():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [1.0, 1.0],
        [2.0, 2.0]
    ])

    query_embeddings = np.array([
        [20.0, 20.0]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    assert scores[0] > 10.0


def test_drift_detection_triggers_camera_alert():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [1.0, 1.0],
        [2.0, 2.0]
    ])

    query_embeddings = np.array([
        [20.0, 20.0]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    result = camera_decision(
        score=float(scores[0]),
        threshold=5.0
    )

    assert result["camera_status"] == "RECHECK_CAMERA"
    assert result["camera_drift_detected"] is True


def test_normal_input_keeps_camera_ok():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [1.0, 1.0],
        [2.0, 2.0]
    ])

    query_embeddings = np.array([
        [0.1, 0.1]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    result = camera_decision(
        score=float(scores[0]),
        threshold=5.0
    )

    assert result["camera_status"] == "CAMERA_OK"


def test_load_rgb_image_accepts_in_memory_image():
    gray_image = Image.new("L", (8, 6), color=128)

    rgb_image = load_rgb_image(gray_image)

    assert rgb_image.mode == "RGB"
    assert rgb_image.size == (8, 6)