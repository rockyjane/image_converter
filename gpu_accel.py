# gpu_accel.py
import cv2
import os

def convert_with_gpu(input_path, output_path, quality=90):
    """
    使用 GPU/OpenCV 進行圖片轉檔
    """
    img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False, "Cannot open image"

    ext = os.path.splitext(output_path)[-1].lower()
    params = []
    if ext in ['.jpg', '.jpeg']:
        params = [cv2.IMWRITE_JPEG_QUALITY, quality]
    elif ext == '.webp':
        params = [cv2.IMWRITE_WEBP_QUALITY, quality]

    cv2.imwrite(output_path, img, params)
    before = os.path.getsize(input_path)
    after = os.path.getsize(output_path)
    return True, {"output_path": output_path, "before_size": before, "after_size": after}