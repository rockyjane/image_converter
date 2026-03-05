from PIL import Image, ImageDraw, ImageFont


def add_text_watermark(image, text="Sample", opacity=128):

    watermark = Image.new("RGBA", image.size)

    draw = ImageDraw.Draw(watermark)

    font = ImageFont.load_default()

    draw.text((20, 20), text, fill=(255, 255, 255, opacity), font=font)

    return Image.alpha_composite(image.convert("RGBA"), watermark)