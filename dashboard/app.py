import streamlit as st

from dashboard.theme import apply_theme
from dashboard.overview import show_overview
from dashboard.image_inspection import show_image_inspection
from dashboard.camera_monitoring import show_camera_monitoring
from dashboard.alert_management import show_alert_management
from dashboard.model_metrics import show_model_metrics

st.set_page_config(
    page_title="Inspection Camera Drift Guard",
    page_icon="📷",
    layout="wide"
)

apply_theme()

st.sidebar.markdown(
    """
    <div class="app-brand">
        <div class="app-brand-mark">IC</div>
        <div>
            <div class="app-brand-name">Inspection Camera<br>Drift Guard</div>
            <div class="app-brand-subtitle">Manufacturing systems</div>
        </div>
    </div>
    <div class="sidebar-section-label">Workspace</div>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "Image Inspection",
        "Camera Monitoring",
        "Alert Management",
        "Model Metrics"
    ]
)

st.sidebar.markdown(
    """
    <div class="sidebar-footer">
        Camera input monitoring<br>
        Drift alerts are not defect classifications.
    </div>
    """,
    unsafe_allow_html=True
)

if page == "Overview":
    show_overview()

elif page == "Image Inspection":
    show_image_inspection()

elif page == "Camera Monitoring":
    show_camera_monitoring()

elif page == "Alert Management":
    show_alert_management()

elif page == "Model Metrics":
    show_model_metrics()