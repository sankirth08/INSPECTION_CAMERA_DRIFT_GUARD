import pandas as pd
import streamlit as st

from dashboard.artifacts import METRICS_DIR, load_scores, load_threshold


def show_alert_management():
    st.caption("ACTION REQUIRED")
    st.title("Alert Management")

    st.write(
        "Review recorded camera-drift events that exceeded the configured threshold."
    )

    try:
        threshold = load_threshold()
        scores = load_scores(METRICS_DIR / "drift_scores.npy")
    except (FileNotFoundError, OSError, KeyError, TypeError, ValueError) as error:
        st.warning(f"Alert data is unavailable: {error}")
        return

    if len(scores) == 0:
        st.info("No drift scores available.")
        return

    alert_rows = [
        {
            "Image Number": index + 1,
            "Drift Score": float(score),
            "Threshold": threshold,
            "Alert": "RECHECK CAMERA",
            "Severity": "Warning",
            "Status": "Pending"
        }
        for index, score in enumerate(scores)
        if score > threshold
    ]

    if not alert_rows:
        st.success("No camera drift alerts detected.")
        return

    alerts_df = pd.DataFrame(alert_rows)

    summary_col, threshold_col = st.columns(2)
    summary_col.metric("Open camera alerts", len(alerts_df))
    threshold_col.metric("Alert threshold", f"{threshold:.4f}")

    st.subheader("Detected alerts")
    with st.container(border=True):
        st.dataframe(alerts_df, width="stretch", hide_index=True)

    details_col, export_col = st.columns([2, 1])
    with details_col:
        selected_image = st.selectbox(
            "Select image number",
            alerts_df["Image Number"].tolist()
        )
        selected_alert = alerts_df[
            alerts_df["Image Number"] == selected_image
        ].iloc[0]
        st.warning(
            f"Image {selected_alert['Image Number']} requires a camera re-check. "
            f"Score: {selected_alert['Drift Score']:.4f} "
            f"(threshold: {threshold:.4f})."
        )
        st.caption(
            "A camera-drift alert is not a product-defect classification."
        )

    with export_col:
        st.markdown("#### Export")
        st.write("Download the current alert list for review.")
        st.download_button(
            "Download alert report",
            data=alerts_df.to_csv(index=False),
            file_name="alert_report.csv",
            mime="text/csv",
            type="primary"
        )