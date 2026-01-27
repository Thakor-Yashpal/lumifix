import os
import uuid
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from app.pipeline.pipeline import enhance_image


router = APIRouter()


OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


@router.post("/enhance")
def enhance(file: UploadFile = File(...)):
    uid = str(uuid.uuid4())

    input_path = f"{OUTPUT_DIR}/{uid}_in.png"
    output_path = f"{OUTPUT_DIR}/{uid}_out.png"


    with open(input_path, "wb") as f:
        f.write(file.file.read())

    enhance_image(input_path, output_path)

    return FileResponse(output_path, media_type="image/png")