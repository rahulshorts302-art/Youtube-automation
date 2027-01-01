
import os
import asyncio
import random
import numpy as np
import edge_tts

from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips
)

W, H = 720, 1280
os.makedirs("output", exist_ok=True)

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
    ("माँ-बाप का प्यार अनमोल होता है।", 4)
]

VOICE_TEXT = " ".join(item[0] for item in STORY)

def get_font(size):
    paths = [
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

async def make_voice():
    speech = edge_tts.Communicate(
        VOICE_TEXT,
        voice="hi-IN-MadhurNeural",
        rate="-5%"
    )
    await speech.save("output/voice.mp3")

def make_scene(text):
    img = Image.new("RGB", (W, H), (20, 15, 45))
    draw = ImageDraw.Draw(img)

    draw.ellipse((240, 250, 480, 490), fill=(230, 175, 130))
    draw.rounded_rectangle(
        (190, 460, 530, 850),
        radius=70,
        fill=(45, 100, 165)
    )

    font = get_font(42)
    draw.text((45, 920), text, font=font, fill="white",
              stroke_width=2, stroke_fill="black")

    draw.text((225, 1190), "SHERA BHAI ❤️",
              font=get_font(30), fill="gold")

    return np.array(img)

def create_video():
    clips = []

    for text, duration in STORY:
        clip = ImageClip(make_scene(text)).set_duration(duration)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    audio = AudioFileClip("output/voice.mp3")

    video = video.set_audio(audio.set_duration(video.duration))
    video.write_videofile(
        "output/shera_bhai_short.mp4",
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    audio.close()
    video.close()

if __name__ == "__main__":
    asyncio.run(make_voice())
    create_video()
    print("Shera Bhai video ready!")
