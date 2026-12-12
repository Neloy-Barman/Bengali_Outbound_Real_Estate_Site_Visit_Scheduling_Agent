from livekit.plugins import cartesia
from configs.stt_cf import (
    CARTESIA_API_KEY,
    CARTESIA_MODEL_NAME,
    DEEPGRAM_LANGUAGE,
    LANGUAGE,
)


def create_cartesia_stt():
    return cartesia.STT(
        api_key=CARTESIA_API_KEY,
        model=CARTESIA_MODEL_NAME,
        language=LANGUAGE,
    )
