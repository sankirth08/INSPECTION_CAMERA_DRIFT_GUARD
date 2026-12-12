from src.decision_engine import camera_decision


def test_camera_ok_decision():
    result = camera_decision(
        score=2.0,
        threshold=5.0
    )

    assert result["camera_status"] == "CAMERA_OK"
    assert result["camera_drift_detected"] is False


def test_recheck_camera_decision():
    result = camera_decision(
        score=10.0,
        threshold=5.0
    )

    assert result["camera_status"] == "RECHECK_CAMERA"
    assert result["camera_drift_detected"] is True


def test_decision_contains_required_fields():
    result = camera_decision(
        score=3.0,
        threshold=5.0
    )

    required_fields = [
        "camera_status",
        "message",
        "drift_score",
        "threshold",
        "camera_drift_detected"
    ]

    for field in required_fields:
        assert field in result


def test_decision_preserves_score_and_threshold():
    result = camera_decision(
        score=7.5,
        threshold=5.0
    )

    assert result["drift_score"] == 7.5
    assert result["threshold"] == 5.0