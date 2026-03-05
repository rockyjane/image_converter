import os
from PIL import Image
import pillow_heif
from formats import SUPPORTED_FORMATS

# 註冊 HEIC opener
pillow_heif.register_heif_opener()


def convert_image(input_path, output_format, output_dir=None, quality=95, overwrite=False):
    """
    核心圖片轉換函式

    input_path: 原始圖片
    output_format: 目標格式 (jpg/png/webp...)
    output_dir: 輸出資料夾
    quality: JPG 品質
    overwrite: 是否覆蓋
    """

    try:

        with Image.open(input_path) as img:

            base_name = os.path.splitext(os.path.basename(input_path))[0]

            # === 輸出資料夾 ===
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
                output_path = os.path.join(output_dir, f"{base_name}.{output_format}")
            else:
                output_path = os.path.splitext(input_path)[0] + f".{output_format}"

            # === 避免覆蓋 ===
            if not overwrite and os.path.exists(output_path):
                return False, "File already exists"

            save_format = SUPPORTED_FORMATS[output_format]["save_format"]

            # === 透明度處理 ===
            if save_format == "JPEG":
                img = img.convert("RGB")

            # === 儲存 ===
            if save_format == "JPEG":
                img.save(output_path, save_format, quality=quality, optimize=True)
            else:
                img.save(output_path, save_format)

        # === 檔案大小比較 ===
        before_size = os.path.getsize(input_path)
        after_size = os.path.getsize(output_path)

        return True, {
            "output_path": output_path,
            "before_size": before_size,
            "after_size": after_size
        }

    except Exception as e:
        return False, str(e)