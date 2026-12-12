from pathlib import Path
import json
import numpy as np

from src.evaluation import evaluate_scores


def run_evaluation(project_dir=None):

    if project_dir is None:
        project_dir = Path(__file__).resolve().parents[1]

    project_dir = Path(project_dir)

    metrics_dir = project_dir / "outputs" / "metrics"

    artifact_dir = project_dir / "artifacts"

    normal_scores = np.load(
        metrics_dir / "normal_scores.npy"
    )

    drift_scores = np.load(
        metrics_dir / "drift_scores.npy"
    )

    threshold_path = artifact_dir / "drift_threshold.json"

    with open(threshold_path, "r") as file:
        threshold_data = json.load(file)

    threshold = (
        threshold_data["threshold"]
        if isinstance(threshold_data, dict)
        else threshold_data
    )

    results, _, _, _ = evaluate_scores(
        normal_scores,
        drift_scores,
        threshold,
        metrics_dir
    )

    return results


if __name__ == "__main__":

    results = run_evaluation()

    print("\nEvaluation Results")

    for metric, value in results.items():
        print(metric, ":", value)