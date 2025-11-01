from livekit.plugins import speechify
from configs.tts_cf import (
    SPEECHIFY_MODEL_ID,
    SPEECHIFY_VOICE_ID
)

def create_speechify_tts():
    return speechify.TTS(
        model=SPEECHIFY_MODEL_ID,
        voice_id=SPEECHIFY_VOICE_ID
    )