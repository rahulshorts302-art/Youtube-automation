
import asyncio
import edge_tts
import os

STORY = """
एक छोटा बच्चा रोज़ अपनी माँ से कहता था।
माँ, मैं बड़ा होकर आपके सारे सपने पूरे करूँगा।
माँ मुस्कुराकर कहती, बेटा बस अच्छा इंसान बनना।
कई साल बीत गए।
एक दिन बेटा बड़ा आदमी बनकर लौटा।
माँ की आँखों में खुशी के आँसू थे।
माँ बाप का प्यार अनमोल होता है।
"""

async def create_voice():
    os.makedirs("output", exist_ok=True)

    voice = "hi-IN-MadhurNeural"

    speech = edge_tts.Communicate(
        text=STORY,
        voice=voice,
        rate="-5%",
        pitch="-2Hz"
    )

    await speech.save("output/voiceover.mp3")
    print("Hindi voiceover created!")

if __name__ == "__main__":
    asyncio.run(create_voice())
