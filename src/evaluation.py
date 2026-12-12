from pathlib import Path
import json
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)


def evaluate_scores(
    normal_scores,
    drift_scores,
    threshold,
    output_dir
):

    normal_scores = np.asarray(
        normal_scores
    ).reshape(-1)

    drift_scores = np.asarray(
        drift_scores
    ).reshape(-1)

    if len(normal_scores) == 0 or len(drift_scores) == 0:
        raise ValueError("Normal and drift scores must both contain samples.")

    y_true = np.concatenate([
        np.zeros(len(normal_scores)),
        np.ones(len(drift_scores))
    ]).astype(int)

    scores = np.concatenate([
        normal_scores,
        drift_scores
    ])

    y_pred = (scores > threshold).astype(int)

    results = {
        "normal_samples": int(len(normal_scores)),
        "drift_samples": int(len(drift_scores)),
        "total_samples": int(len(y_true)),
        "threshold": float(threshold),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1_score": float(f1_score(y_true, y_pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_true, scores))
    }

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    pd.DataFrame([results]).to_csv(
        output_dir / "evaluation_results.csv",
        index=False
    )

    with open(
        output_dir / "evaluation_summary.json",
        "w"
    ) as file:

        json.dump(results, file, indent=4)

    cm = confusion_matrix(y_true, y_pred)

    np.save(
        output_dir / "confusion_matrix.npy",
        cm
    )

    print("\nEvaluation Results")

    for key, value in results.items():
        print(f"{key}: {value}")

    print("\nClassification Report")

    print(
        classification_report(
            y_true,
            y_pred,
            target_names=["Normal", "Camera Drift"],
            zero_division=0
        )
    )

    return results, y_true, y_pred, scores


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parents[1]

    metrics_dir = project_dir / "outputs" / "metrics"

    artifact_dir = project_dir / "artifacts"

    normal_scores = np.load(
        metrics_dir / "normal_scores.npy"
    )

    drift_scores = np.load(
        metrics_dir / "drift_scores.npy"
    )

    with open(
        artifact_dir / "drift_threshold.json",
        "r"
    ) as file:

        threshold_data = json.load(file)

    threshold = (
        threshold_data["threshold"]
        if isinstance(threshold_data, dict)
        else threshold_data
    )

    evaluate_scores(
        normal_scores,
        drift_scores,
        threshold,
        metrics_dir
    )