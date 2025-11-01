from livekit.plugins import groq
from configs.stt_cf import (
    GROQ_API_KEY,
    GROQ_MODEL_NAME
)

def create_groq_stt():
    return groq.STT(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL_NAME,
        detect_language=True,
        language='muliti'
    )