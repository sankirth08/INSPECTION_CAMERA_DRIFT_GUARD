__all__ = [
    "find_images",
    "load_rgb_image",
    "score_embeddings",
    "camera_decision"
]


def __getattr__(name):
    if name in {"find_images", "load_rgb_image"}:
        from .data_loader import find_images, load_rgb_image

        return {
            "find_images": find_images,
            "load_rgb_image": load_rgb_image
        }[name]

    if name == "score_embeddings":
        from .drift_detector import score_embeddings

        return score_embeddings

    if name == "camera_decision":
        from .decision_engine import camera_decision

        return camera_decision

    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")