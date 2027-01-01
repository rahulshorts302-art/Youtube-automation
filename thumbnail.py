
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920

def create_thumbnail():
    img = Image.new("RGB", (W, H), (20, 15, 45))
    draw = ImageDraw.Draw(img)

    # Background glow
    for i in range(12):
        margin = i * 35
        draw.rectangle(
            (margin, margin, W-margin, H-margin),
            outline=(55+i*5, 35+i*3, 90+i*5),
            width=8
        )

    # Main heading
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font = ImageFont.truetype(font_path, 95)

    lines = [
        "माँ का",
        "आखिरी",
        "सपना ❤️"
    ]

    y = 570
    for line in lines:
        box = draw.textbbox((0, 0), line, font=font)
        x = (W - (box[2]-box[0])) // 2
        draw.text((x+5, y+5), line, font=font, fill="black")
        draw.text((x, y), line, font=font, fill="white")
        y += 150

    # Channel branding
    brand_font = ImageFont.truetype(font_path, 48)
    draw.text((320, 1450), "SHERA BHAI", font=brand_font,
              fill=(255, 205, 70))

    os.makedirs("output", exist_ok=True)
    img.save("output/thumbnail.jpg", quality=95)
    print("Thumbnail created!")

if __name__ == "__main__":
    create_thumbnail()
