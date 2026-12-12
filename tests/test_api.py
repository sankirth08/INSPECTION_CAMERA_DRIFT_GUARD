import json

from fastapi.testclient import TestClient

from api.main import app
import api.main as api_main

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert "status" in response.json()


def test_threshold_endpoint(tmp_path, monkeypatch):
    threshold_file = tmp_path / "drift_threshold.json"

    threshold_file.write_text(
        json.dumps({"threshold": 5.0})
    )

    monkeypatch.setattr(
        api_main,
        "THRESHOLD_PATH",
        threshold_file
    )

    response = client.get("/threshold")

    assert response.status_code == 200
    assert response.json()["drift_threshold"] == 5.0


def test_camera_ok_prediction(tmp_path, monkeypatch):
    threshold_file = tmp_path / "drift_threshold.json"

    threshold_file.write_text(
        json.dumps({"threshold": 5.0})
    )

    monkeypatch.setattr(
        api_main,
        "THRESHOLD_PATH",
        threshold_file
    )

    response = client.post(
        "/predict-score",
        json={"drift_score": 2.0}
    )

    assert response.status_code == 200
    assert response.json()["decision"] == "CAMERA_OK"


def test_recheck_camera_prediction(tmp_path, monkeypatch):
    threshold_file = tmp_path / "drift_threshold.json"

    threshold_file.write_text(
        json.dumps({"threshold": 5.0})
    )

    monkeypatch.setattr(
        api_main,
        "THRESHOLD_PATH",
        threshold_file
    )

    response = client.post(
        "/predict-score",
        json={"drift_score": 10.0}
    )

    assert response.status_code == 200
    assert response.json()["decision"] == "RECHECK_CAMERA"


def test_negative_drift_score_is_rejected():
    response = client.post(
        "/predict-score",
        json={"drift_score": -2.0}
    )

    assert response.status_code == 422


def test_metrics_endpoint_reads_existing_evaluation_summary(tmp_path, monkeypatch):
    metrics_file = tmp_path / "evaluation_summary.json"
    metrics_file.write_text(
        json.dumps({"accuracy": 0.75, "f1_score": 0.6}),
        encoding="utf-8"
    )
    monkeypatch.setattr(api_main, "METRICS_PATH", metrics_file)

    response = client.get("/metrics")

    assert response.status_code == 200
    assert response.json() == {"accuracy": 0.75, "f1_score": 0.6}


def test_metrics_endpoint_falls_back_to_evaluation_metrics_json(
    tmp_path,
    monkeypatch
):
    summary_file = tmp_path / "evaluation_summary.json"
    alternate_file = tmp_path / "evaluation_metrics.json"
    alternate_file.write_text(
        json.dumps({"accuracy": 0.8}),
        encoding="utf-8"
    )
    monkeypatch.setattr(api_main, "METRICS_PATH", summary_file)
    monkeypatch.setattr(api_main, "ALTERNATE_METRICS_PATH", alternate_file)

    response = client.get("/metrics")

    assert response.status_code == 200
    assert response.json() == {"accuracy": 0.8}


def test_monitoring_summary_uses_saved_drift_scores(tmp_path, monkeypatch):
    import numpy as np

    metrics_dir = tmp_path / "metrics"
    metrics_dir.mkdir()
    np.save(metrics_dir / "drift_scores.npy", np.array([1.0, 6.0, 10.0]))

    threshold_file = tmp_path / "drift_threshold.json"
    threshold_file.write_text(
        json.dumps({"threshold": 5.0}),
        encoding="utf-8"
    )
    monkeypatch.setattr(api_main, "METRICS_DIR", metrics_dir)
    monkeypatch.setattr(api_main, "THRESHOLD_PATH", threshold_file)

    response = client.get("/monitoring-summary")

    assert response.status_code == 200
    assert response.json() == {
        "total_images": 3,
        "camera_ok": 1,
        "recheck_camera": 2,
        "threshold": 5.0
    }