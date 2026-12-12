from livekit.plugins import cartesia
from configs.stt_cf import DEEPGRAM_SAMPLE_RATE
from configs.tts_cf import (
    CARTESIA_API_KEY,
    CARTESIA_MODEL_ID,
    CARTESIA_VOICE_ID,
    LANGUAGE,
)


def create_cartesia_tts():
    return cartesia.TTS(
        api_key=CARTESIA_API_KEY,
        model=CARTESIA_MODEL_ID,
        voice=CARTESIA_VOICE_ID,
        sample_rate=DEEPGRAM_SAMPLE_RATE,
        language=LANGUAGE,
    )
