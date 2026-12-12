from livekit.plugins import speechify
from configs.tts_cf import SPEECHIFY_API_KEY, SPEECHIFY_MODEL_ID, SPEECHIFY_VOICE_ID


def create_speechify_tts():
    return speechify.TTS(
        api_key=SPEECHIFY_API_KEY,
        model=SPEECHIFY_MODEL_ID,
        voice_id=SPEECHIFY_VOICE_ID,
        # base_url="https://api.speechify.ai",
    )
