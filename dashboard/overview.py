import pandas as pd
import streamlit as st

from dashboard.artifacts import (
    METRICS_DIR,
    load_reference_count,
    load_scores,
    load_threshold
)


def show_overview():
    st.caption("CAMERA INPUT RELIABILITY")
    st.title("Overview")

    st.write(
        "Monitor image-quality changes before they affect automated "
        "inspection."
    )

    threshold = None
    try:
        threshold = load_threshold()
    except (FileNotFoundError, OSError, KeyError, TypeError, ValueError) as error:
        st.warning(f"Drift threshold is unavailable: {error}")

    reference_count = None
    try:
        reference_count = load_reference_count()
    except (FileNotFoundError, OSError, ValueError) as error:
        st.warning(f"Reference embeddings are unavailable: {error}")

    normal_scores = None
    normal_scores_path = METRICS_DIR / "normal_scores.npy"
    try:
        normal_scores = load_scores(normal_scores_path)
    except (FileNotFoundError, OSError, ValueError) as error:
        st.warning(f"Normal reference scores are unavailable: {error}")

    drift_scores = None
    try:
        drift_scores = load_scores(METRICS_DIR / "drift_scores.npy")
    except (FileNotFoundError, OSError, ValueError) as error:
        st.info(f"Drift score history is unavailable: {error}")

    st.subheader("System snapshot")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "Reference images",
        reference_count if reference_count is not None else "Unavailable"
    )
    col2.metric(
        "Normal score samples",
        len(normal_scores) if normal_scores is not None else "Unavailable"
    )
    col3.metric(
        "Drift threshold",
        f"{threshold:.4f}" if threshold is not None else "Unavailable"
    )
    col4.metric("Monitored drift categories", "4")

    st.subheader("Monitoring summary")
    if threshold is not None and drift_scores is not None:
        recheck_count = int((drift_scores > threshold).sum())
        camera_ok_count = len(drift_scores) - recheck_count
        summary_col1, summary_col2, summary_col3 = st.columns(3)
        summary_col1.metric("Images scored", len(drift_scores))
        summary_col2.metric("Camera OK", camera_ok_count)
        summary_col3.metric("Recheck camera", recheck_count)
    else:
        st.info("Monitoring summary requires a valid threshold and drift_scores.npy.")

    st.subheader("What the system monitors")
    drift_types = [
        ("01", "Dim lighting", "Reduced image brightness"),
        ("02", "Image blur", "Loss of image sharpness"),
        ("03", "Camera tilt", "Change in image orientation"),
        ("04", "Recolouring", "Change in colour characteristics")
    ]
    columns = st.columns(4)
    for column, (number, name, description) in zip(columns, drift_types):
        with column:
            with st.container(border=True):
                st.caption(number)
                st.markdown(f"### {name}")
                st.write(description)

    st.subheader("Reference score profile")
    with st.container(border=True):
        if normal_scores is not None and len(normal_scores) > 0:
            score_col, summary_col = st.columns([3, 1])
            with score_col:
                score_df = pd.DataFrame({
                    "Normal drift score": normal_scores
                })
                st.line_chart(score_df, height=260)
            with summary_col:
                st.metric("Samples", len(normal_scores))
                st.metric("Minimum", f"{normal_scores.min():.4f}")
                st.metric("Maximum", f"{normal_scores.max():.4f}")
        else:
            st.info(f"Normal score data is not available at {normal_scores_path}.")

    st.info(
        "A camera drift alert requests a camera re-check. It does not "
        "classify the inspected part as defective."
    )