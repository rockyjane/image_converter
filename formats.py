"""
支援格式設定

extensions: 可接受的副檔名
save_format: Pillow 儲存格式
"""

SUPPORTED_FORMATS = {
    "jpg": {
        "extensions": ["jpg", "jpeg"],
        "save_format": "JPEG"
    },
    "png": {
        "extensions": ["png"],
        "save_format": "PNG"
    },
    "webp": {
        "extensions": ["webp"],
        "save_format": "WEBP"
    },
    "bmp": {
        "extensions": ["bmp"],
        "save_format": "BMP"
    },
    "tiff": {
        "extensions": ["tiff", "tif"],
        "save_format": "TIFF"
    }
}


def is_supported_file(path):
    """
    檢查檔案是否為支援圖片格式
    """
    ext = path.split(".")[-1].lower()

    for fmt in SUPPORTED_FORMATS.values():
        if ext in fmt["extensions"]:
            return True

    # HEIC 支援
    if ext in ["heic", "heif"]:
        return True

    return False