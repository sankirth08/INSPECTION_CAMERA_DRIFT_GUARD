import streamlit as st

from dashboard.artifacts import FIGURES_DIR, load_evaluation_metrics


def show_model_metrics():
    st.caption("RECORDED EVALUATION")
    st.title("Model Performance Metrics")

    st.write(
        "Review measured camera-drift performance from the saved evaluation run."
    )

    try:
        metrics_path, metrics = load_evaluation_metrics()
    except (FileNotFoundError, OSError, ValueError) as error:
        st.warning(
            f"Evaluation metrics are unavailable: {error} "
            "Run the existing evaluation pipeline to generate them."
        )
        metrics = {}
    else:
        st.caption(f"Loaded recorded results from {metrics_path.name}.")

    metric_names = (
        "accuracy",
        "precision",
        "recall",
        "f1_score",
        "roc_auc"
    )
    available_metrics = {}
    for name in metric_names:
        value = metrics.get(name)
        if isinstance(value, (int, float)) and 0 <= value <= 1:
            available_metrics[name] = value
        elif value is not None:
            st.warning(f"Ignoring invalid recorded metric: {name}.")

    if available_metrics:
        columns = st.columns(len(available_metrics))
        for column, (name, value) in zip(columns, available_metrics.items()):
            column.metric(
                name.replace("_", " ").title(),
                f"{value:.4f}"
            )
    elif metrics:
        st.info("The evaluation file does not contain usable performance metrics.")

    st.divider()
    st.subheader("Evaluation plots")
    confusion_path = FIGURES_DIR / "confusion_matrix.png"
    roc_path = FIGURES_DIR / "roc_curve.png"
    confusion_col, roc_col = st.columns(2)

    with confusion_col:
        st.markdown("#### Confusion matrix")
        if confusion_path.exists():
            with st.container(border=True):
                st.image(str(confusion_path), width="stretch")
        else:
            st.info("Confusion matrix image has not been generated.")

    with roc_col:
        st.markdown("#### ROC curve")
        if roc_path.exists():
            with st.container(border=True):
                st.image(str(roc_path), width="stretch")
        else:
            st.info("ROC curve image has not been generated.")