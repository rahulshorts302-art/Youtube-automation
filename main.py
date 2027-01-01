
import os
import random
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from moviepy.editor import ImageClip, AudioClip, concatenate_videoclips

WIDTH = 720
HEIGHT = 1280
FPS = 24
OUTPUT = "shera_bhai_short.mp4"

STORY = [
    ("एक छोटा बच्चा रोज़", 3),
    ("अपनी माँ से कहता था...", 3),
    ("माँ, मैं बड़ा होकर", 3),
    ("आपके सारे सपने पूरे करूँगा।", 4),
    ("माँ मुस्कुराकर कहती...", 3),
    ("बेटा, बस अच्छा इंसान बनना।", 4),
    ("कई साल बीत गए...", 3),
    ("एक दिन बेटा बड़ा आदमी बनकर लौटा।", 4),
    ("माँ की आँखों में खुशी के आँसू थे।", 4),
    ("माँ-बाप का प्यार अनमोल होता है ❤️", 4)
]

def get_font(size):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def make_scene(text, index):
    img = Image.new("RGB", (WIDTH, HEIGHT), (15, 20, 45))
    draw = ImageDraw.Draw(img)

    # Background decoration
    for _ in range(30):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        draw.ellipse((x, y, x+4, y+4), fill=(90, 100, 145))

    # Simple illustration
    draw.ellipse((260, 270, 460, 470), fill=(230, 175, 130))
    draw.rounded_rectangle(
        (210, 450, 510, 850),
        radius=80,
        fill=(40, 100, 160)
    )

    font = get_font(43)
    lines = []
    words = text.split()
    current = ""

    for word in words:
        test = (current + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] < 630:
            current = test
        else:
            lines.append(current)
            current = word

    if current:
        lines.append(current)

    y = 900
    for line in lines:
        box = draw.textbbox((0, 0), line, font=font)
        x = (WIDTH - (box[2] - box[0])) // 2
        draw.text((x+2, y+2), line, font=font, fill="black")
        draw.text((x, y), line, font=font, fill="white")
        y += 65

    draw.text((230, 1190), "SHERA BHAI ❤️",
              font=get_font(30), fill=(255, 200, 70))

    return np.array(img)

def make_video():
    clips = []

    for i, (text, duration) in enumerate(STORY):
        frame = make_scene(text, i)
        clip = ImageClip(frame).set_duration(duration)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    video = video.set_fps(FPS)

    # Soft background music
    audio = AudioClip(
        lambda t: 0.035 * np.sin(2 * np.pi * 220 * t),
        duration=video.duration,
        fps=44100
    )
    video = video.set_audio(audio)

    video.write_videofile(
        OUTPUT,
        fps=FPS,
        codec="libx264",
        audio_codec="aac"
    )

    print("Video ready:", OUTPUT)

if __name__ == "__main__":
    make_video()
