# plugins/sample_plugin.py
from PIL import ImageEnhance

def apply(image):
    """
    範例插件：降低彩度
    """
    enhancer = ImageEnhance.Color(image)
    return enhancer.enhance(0.5)