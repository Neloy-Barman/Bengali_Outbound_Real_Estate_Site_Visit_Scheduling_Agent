from livekit.plugins import deepgram
from config import DEEPGRAM_API_KEY

stt = deepgram.STT(
    api_key=DEEPGRAM_API_KEY,
    model='nova-3-general',
    language='multi',
    numerals=True,
    punctuate=True
)