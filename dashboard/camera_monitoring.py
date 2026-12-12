import numpy as np
import pandas as pd
import streamlit as st

from dashboard.artifacts import METRICS_DIR, load_scores, load_threshold


def show_camera_monitoring():
    st.caption("RECORDED DRIFT SCORES")
    st.title("Camera Monitoring")

    st.write(
        "Review the recorded drift-score history against the active threshold."
    )

    try:
        threshold = load_threshold()
    except (FileNotFoundError, OSError, KeyError, TypeError, ValueError) as error:
        st.error(f"Drift threshold is unavailable: {error}")
        return

    try:
        scores = load_scores(METRICS_DIR / "drift_scores.npy")
    except (FileNotFoundError, OSError, ValueError) as error:
        st.warning(f"Drift score history is unavailable: {error}")
        return

    if len(scores) == 0:
        st.warning("The drift score file is empty.")
        return

    decisions = [
        "RECHECK CAMERA" if score > threshold else "CAMERA OK"
        for score in scores
    ]

    df = pd.DataFrame({
        "Image Number": np.arange(1, len(scores) + 1),
        "Drift Score": scores,
        "Configured Threshold": threshold,
        "Camera Status": decisions
    })

    drift_count = int(sum(score > threshold for score in scores))
    normal_count = len(scores) - drift_count

    latest_status = decisions[-1]
    status_col, ok_col, recheck_col, threshold_col = st.columns(4)
    status_col.metric("Latest camera status", latest_status)
    ok_col.metric("Camera OK", normal_count)
    recheck_col.metric("Recheck camera", drift_count)
    threshold_col.metric("Configured threshold", f"{threshold:.4f}")

    st.divider()

    st.subheader("Drift score history")
    with st.container(border=True):
        st.line_chart(
            df.set_index("Image Number")[["Drift Score", "Configured Threshold"]],
            height=330
        )

    with st.expander("View scored image history"):
        st.dataframe(df, width="stretch")
        st.download_button(
            "Download monitoring report",
            data=df.to_csv(index=False),
            file_name="camera_monitoring_results.csv",
            mime="text/csv"
        )