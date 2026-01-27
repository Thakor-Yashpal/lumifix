from app.pipeline.face_restore import restore_faces
from app.pipeline.low_light import enhance_low_light
from app.pipeline.upscale import upscale_image


def enhance_image(input_path: str, output_path: str):
    """
    Full enhancement pipeline:
    1. Face restoration
    2. Low-light enhancement
    3. Upscaling
    """

    img = restore_faces(input_path)
    img = enhance_low_light(img)
    img = upscale_image(img)
    img.save(output_path)
