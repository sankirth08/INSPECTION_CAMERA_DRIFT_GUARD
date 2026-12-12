from io import BytesIO

import streamlit as st
from PIL import Image, UnidentifiedImageError

from dashboard.artifacts import (
    PROJECT_DIR,
    REFERENCE_EMBEDDINGS_PATH,
    THRESHOLD_PATH
)

DINO_CACHE_DIR = PROJECT_DIR / ".cache" / "torch" / "hub"
DINO_CHECKPOINT_PATH = (
    DINO_CACHE_DIR / "checkpoints" / "dinov2_vits14_pretrain.pth"
)
DINO_REPOSITORY_PATH = DINO_CACHE_DIR / "facebookresearch_dinov2_main"


@st.cache_resource(show_spinner=False)
def load_detector():
    from src.inference import CameraDriftInference

    return CameraDriftInference(
        REFERENCE_EMBEDDINGS_PATH,
        THRESHOLD_PATH
    )


def show_image_inspection():
    st.caption("SINGLE IMAGE ANALYSIS")
    st.title("Image Inspection")

    st.write(
        "Review an image and, when the configured model is available, "
        "run the calibrated camera-drift check."
    )

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "bmp"]
    )

    if uploaded_file is None:
        st.info("Upload an image to begin.")
        return

    try:
        image = Image.open(BytesIO(uploaded_file.getvalue())).convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError) as error:
        st.error(f"Could not read the uploaded image: {error}")
        return

    image_col, details_col = st.columns([1.5, 1])
    with image_col:
        st.subheader("Inspection Image")
        st.image(
            image,
            caption="Uploaded camera image",
            width="stretch"
        )

    with details_col:
        st.subheader("Image Information")
        with st.container(border=True):
            st.write(f"**Dimensions**  \n{image.width} × {image.height} px")
            st.write(f"**Format**  \n{uploaded_file.type}")
            st.write(f"**File size**  \n{uploaded_file.size / 1024:.2f} KB")

    st.divider()

    allow_download = st.checkbox(
        "Download DINOv2 files to the local D: drive cache if needed",
        value=False
    )
    cache_available = (
        DINO_CHECKPOINT_PATH.is_file()
        and DINO_REPOSITORY_PATH.is_dir()
    )

    if not cache_available and not allow_download:
        st.info(
            "The DINOv2 checkpoint is not cached locally, so inference is "
            "currently unavailable. Enable the download option to fetch "
            "the public model files into this project's .cache/torch folder."
        )
        return

    if st.button("Run camera drift check"):
        with st.spinner("Extracting image features and scoring drift..."):
            try:
                detector = load_detector()
                result = detector.predict(image)
            except (
                FileNotFoundError,
                ImportError,
                OSError,
                RuntimeError,
                TypeError,
                ValueError
            ) as error:
                st.error(f"Drift detection could not run: {error}")
                return

        st.subheader("Camera assessment")
        result_col, score_col, threshold_col = st.columns(3)
        with result_col:
            if result["camera_status"] == "CAMERA_OK":
                st.success(result["camera_status"])
            else:
                st.warning(result["camera_status"])
        score_col.metric("Drift score", f"{result['drift_score']:.4f}")
        threshold_col.metric("Configured threshold", f"{result['threshold']:.4f}")
        st.caption(
            "Camera-condition assessment only; it is not a product-defect decision."
        )