# converter.py
import os
from PIL import Image
import pillow_heif
from formats import SUPPORTED_FORMATS
from watermark import add_text_watermark
from plugins import load_plugins
from gpu_accel import convert_with_gpu

# 註冊 HEIC opener
pillow_heif.register_heif_opener()

plugins = load_plugins()  # 載入插件

def convert_image(input_path, output_format, output_dir=None, quality=90, overwrite=False, watermark=False, use_gpu=False):
    """
    核心圖片轉檔

    input_path: 原始圖片
    output_format: 目標格式 (jpg/png/webp...)
    output_dir: 輸出資料夾
    quality: JPG 品質
    overwrite: 是否覆蓋
    watermark: 是否浮水印
    use_gpu: 是否 GPU 優先
    """
    try:
        base_name = os.path.splitext(os.path.basename(input_path))[0]
        # 輸出資料夾
        output_path = os.path.join(output_dir, f"{base_name}.{output_format}") if output_dir else os.path.splitext(input_path)[0] + f".{output_format}"

        # 避免覆蓋
        if not overwrite and os.path.exists(output_path):
            return False, "File exists"

        # GPU 優先
        if use_gpu:
            return convert_with_gpu(input_path, output_path, quality)

        with Image.open(input_path) as img:
            save_format = SUPPORTED_FORMATS[output_format]["save_format"]
            # 透明度處理
            if save_format == "JPEG":
                img = img.convert("RGB")

            # 浮水印
            if watermark:
                img = add_text_watermark(img)

            for plugin in plugins:
                img = plugin.apply(img)

            # 儲存
            if save_format == "JPEG":
                img.save(output_path, save_format, quality=quality, optimize=True)
            else:
                img.save(output_path, save_format)

        # 檔案大小比較
        before = os.path.getsize(input_path)
        after = os.path.getsize(output_path)
        return True, {"output_path": output_path, "before_size": before, "after_size": after}

    except Exception as e:
        return False, str(e)