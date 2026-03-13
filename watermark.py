from PIL import Image, ImageDraw, ImageFont

def add_text_watermark(image, text="ImageConverterPro"):
    """
    在圖片右下角加入白色文字浮水印
    """
    # 確保圖片是 RGBA
    if image.mode != "RGBA":
        image = image.convert("RGBA")

    watermark = Image.new("RGBA", image.size)
    draw = ImageDraw.Draw(watermark)
    font = ImageFont.load_default()

    # 計算文字大小，避免超出圖片
    text_w, text_h = draw.textsize(text, font=font)
    x = max(image.width - text_w - 10, 0)
    y = max(image.height - text_h - 10, 0)

    # 白色文字，不透明
    draw.text((x, y), text, fill=(255,255,255,255), font=font)

    # 將浮水印合併到原圖
    result = Image.alpha_composite(image, watermark)

    # 如果最後要存成 JPG，轉回 RGB
    return result.convert("RGB")