from PIL import Image, ImageEnhance, ImageFilter
import logging

logger = logging.getLogger(__name__)

class Upscaler:
    """
    Image upscaling and sharpening module
    
    Current: PIL-based Lanczos resampling with sharpening
    Future: Replace with Real-ESRGAN or similar super-resolution model
    """
    
    def __init__(self, scale_factor=1.5, max_dimension=2048):
        """
        Initialize upscaler
        
        Args:
            scale_factor: Upscaling factor (default 1.5x)
            max_dimension: Maximum output dimension to prevent memory issues
        """
        self.scale_factor = scale_factor
        self.max_dimension = max_dimension
        logger.info(f"Upscaler initialized: {scale_factor}x scale, max dimension {max_dimension}px")
    
    def upscale(self, image: Image.Image) -> Image.Image:
        """
        Upscale and sharpen image
        
        Args:
            image: PIL Image object
            
        Returns:
            Upscaled and sharpened image
        """
        try:
            original_size = image.size
            
            # Calculate new size
            new_width = int(original_size[0] * self.scale_factor)
            new_height = int(original_size[1] * self.scale_factor)
            
            # Cap at max dimension
            if new_width > self.max_dimension or new_height > self.max_dimension:
                ratio = min(self.max_dimension / new_width, self.max_dimension / new_height)
                new_width = int(new_width * ratio)
                new_height = int(new_height * ratio)
                logger.info(f"Capping size at max dimension: {new_width}x{new_height}")
            
            logger.info(f"Upscaling from {original_size} to {new_width}x{new_height}")
            
            # Upscale using high-quality Lanczos resampling
            upscaled = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Apply sharpening
            sharpened = upscaled.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
            
            # Enhance clarity
            enhancer = ImageEnhance.Sharpness(sharpened)
            enhanced = enhancer.enhance(1.2)
            
            logger.info("Upscaling and sharpening complete")
            
            return enhanced
            
        except Exception as e:
            logger.error(f"Error in upscaling: {str(e)}")
            return image
    
    def enhance_details(self, image: Image.Image) -> Image.Image:
        """
        Enhance image details without upscaling
        
        Useful for images that are already high resolution
        """
        try:
            # Apply edge enhancement
            enhanced = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
            
            # Blend with original (50/50)
            from PIL import ImageChops
            result = ImageChops.blend(image, enhanced, 0.5)
            
            return result
            
        except Exception as e:
            logger.error(f"Error enhancing details: {str(e)}")
            return image
