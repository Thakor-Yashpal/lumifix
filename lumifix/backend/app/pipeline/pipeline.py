from PIL import Image
from app.pipeline.face_restore import FaceRestorer
from app.pipeline.low_light import LowLightEnhancer
from app.pipeline.upscale import Upscaler
import logging

logger = logging.getLogger(__name__)

class EnhancementPipeline:
    """
    Main image enhancement pipeline
    
    This pipeline is designed to be modular and extensible.
    Current implementation uses safe placeholder algorithms.
    Future versions can easily plug in:
    - GFPGAN for face restoration
    - Real-ESRGAN for super-resolution
    - Advanced low-light enhancement models
    """
    
    def __init__(self):
        self.face_restorer = FaceRestorer()
        self.low_light_enhancer = LowLightEnhancer()
        self.upscaler = Upscaler()
        logger.info("Enhancement pipeline initialized")
    
    def process(self, image: Image.Image) -> Image.Image:
        """
        Process image through the enhancement pipeline
        
        Args:
            image: PIL Image object
            
        Returns:
            Enhanced PIL Image object
        """
        logger.info(f"Starting enhancement pipeline for image size: {image.size}")
        
        # Step 1: Low-light enhancement
        logger.info("Step 1: Low-light enhancement")
        enhanced = self.low_light_enhancer.enhance(image)
        
        # Step 2: Face restoration (if faces detected)
        logger.info("Step 2: Face restoration")
        enhanced = self.face_restorer.restore(enhanced)
        
        # Step 3: Upscaling and sharpening
        logger.info("Step 3: Upscaling")
        enhanced = self.upscaler.upscale(enhanced)
        
        logger.info(f"Enhancement pipeline complete. Output size: {enhanced.size}")
        
        return enhanced
