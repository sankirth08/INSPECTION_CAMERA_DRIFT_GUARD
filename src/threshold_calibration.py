from pathlib import Path
import json
import numpy as np


def calibrate_threshold(
    normal_scores,
    percentile=99,
    output_path=None
):

    normal_scores = np.asarray(
        normal_scores,
        dtype=np.float32
    ).reshape(-1)

    if len(normal_scores) == 0:
        raise ValueError("Normal scores are empty.")

    threshold = float(
        np.percentile(
            normal_scores,
            percentile
        )
    )

    result = {
        "threshold": threshold,
        "percentile": percentile,
        "normal_sample_count": len(normal_scores)
    }

    if output_path:

        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(output_path, "w") as file:
            json.dump(result, file, indent=4)

    print("Calibrated threshold:", threshold)

    return result