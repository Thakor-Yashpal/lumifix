from PIL import Image


def restore_faces(image_path: str) -> Image.Image:
    """
    Placeholder face restoration.
    This keeps the pipeline working.
    GFPGAN can be plugged in later.
    """
    return Image.open(image_path).convert("RGB")
