def camera_decision(score, threshold):

    score = float(score)

    threshold = float(threshold)

    drift_detected = score > threshold

    if drift_detected:

        status = "RECHECK_CAMERA"

        message = (
            "Camera drift detected. "
            "Please re-check camera conditions."
        )

    else:

        status = "CAMERA_OK"

        message = (
            "Camera input appears normal."
        )

    return {
        "camera_status": status,
        "message": message,
        "drift_score": score,
        "threshold": threshold,
        "camera_drift_detected": drift_detected
    }