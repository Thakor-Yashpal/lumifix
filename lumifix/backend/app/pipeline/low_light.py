from PIL import Image, ImageEnhance, ImageStat
import logging

logger = logging.getLogger(__name__)

class LowLightEnhancer:
    """
    Low-light image enhancement module
    
    Current: PIL-based adaptive enhancement
    Future: Replace with advanced models like Zero-DCE, EnlightenGAN, or custom CNN
    """
    
    def __init__(self):
        logger.info("LowLightEnhancer initialized")
    
    def enhance(self, image: Image.Image) -> Image.Image:
        """
        Enhance low-light images
        
        Uses adaptive enhancement based on image brightness
        
        Args:
            image: PIL Image object
            
        Returns:
            Enhanced image
        """
        try:
            # Calculate image brightness
            brightness = self._calculate_brightness(image)
            logger.info(f"Image brightness: {brightness:.2f}")
            
            # Adaptive enhancement based on brightness
            enhanced = image.copy()
            
            # If image is dark (brightness < 100), apply enhancement
            if brightness < 100:
                enhancement_factor = 1.0 + (100 - brightness) / 100
                enhancement_factor = min(enhancement_factor, 1.8)  # Cap at 1.8x
                
                logger.info(f"Applying brightness enhancement: {enhancement_factor:.2f}x")
                
                # Enhance brightness
                enhancer = ImageEnhance.Brightness(enhanced)
                enhanced = enhancer.enhance(enhancement_factor)
                
                # Enhance contrast slightly
                enhancer = ImageEnhance.Contrast(enhanced)
                enhanced = enhancer.enhance(1.2)
                
                # Enhance color saturation
                enhancer = ImageEnhance.Color(enhanced)
                enhanced = enhancer.enhance(1.1)
            else:
                logger.info("Image brightness acceptable, minimal enhancement applied")
                # Slight contrast boost for normal images
                enhancer = ImageEnhance.Contrast(enhanced)
                enhanced = enhancer.enhance(1.1)
            
            return enhanced
            
        except Exception as e:
            logger.error(f"Error in low-light enhancement: {str(e)}")
            return image
    
    def _calculate_brightness(self, image: Image.Image) -> float:
        """
        Calculate average brightness of image
        
        Returns:
            Average brightness (0-255)
        """
        try:
            # Convert to grayscale for brightness calculation
            grayscale = image.convert('L')
            stat = ImageStat.Stat(grayscale)
            return stat.mean[0]
        except:
            return 128  # Default middle brightness
