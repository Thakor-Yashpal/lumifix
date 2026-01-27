from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from app.pipeline.pipeline import EnhancementPipeline
import io
import logging
from PIL import Image

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize the enhancement pipeline
pipeline = EnhancementPipeline()

@router.post("/enhance")
async def enhance_image(file: UploadFile = File(...)):
    """
    Enhance an uploaded image
    
    Args:
        file: Uploaded image file (JPEG, PNG, WEBP)
        
    Returns:
        Enhanced image file
    """
    
    # Validate file type
    allowed_types = ["image/jpeg", "image/jpg", "image/png", "image/webp"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed types: {', '.join(allowed_types)}"
        )
    
    try:
        # Read uploaded image
        contents = await file.read()
        input_image = Image.open(io.BytesIO(contents))
        
        # Convert RGBA to RGB if necessary
        if input_image.mode == 'RGBA':
            background = Image.new('RGB', input_image.size, (255, 255, 255))
            background.paste(input_image, mask=input_image.split()[3])
            input_image = background
        elif input_image.mode != 'RGB':
            input_image = input_image.convert('RGB')
        
        logger.info(f"Processing image: {file.filename}, size: {input_image.size}")
        
        # Run enhancement pipeline
        enhanced_image = pipeline.process(input_image)
        
        # Convert to bytes
        output_buffer = io.BytesIO()
        enhanced_image.save(output_buffer, format='PNG', quality=95)
        output_buffer.seek(0)
        
        logger.info(f"Enhancement complete for: {file.filename}")
        
        # Return enhanced image
        return StreamingResponse(
            output_buffer,
            media_type="image/png",
            headers={
                "Content-Disposition": f"attachment; filename=enhanced_{file.filename}",
                "X-Processing-Info": "AI-Enhanced by LumiFix"
            }
        )
        
    except Exception as e:
        logger.error(f"Error processing image: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )
