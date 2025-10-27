from livekit.plugins import speechify
from config import SPEECHIFY_API_KEY

tts = speechify.TTS(
    api_key=SPEECHIFY_API_KEY,
    model='simba-multilingual',
    voice_id='priya',
    text_normalization=True
)