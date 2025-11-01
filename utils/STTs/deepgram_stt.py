from livekit.plugins import deepgram
from configs.stt_cf import (
    DIARIZE,
    NUMERALS,
    PUNCTUATE,
    ENDPOINTING,
    SMART_FORMAT,
    INTERIM_RESULTS,
    PROFANITY_FILTER,
    DEEPGRAM_API_KEY,
    DEEPGRAM_LANGUAGE,
    DEEPGRAM_MODEL_NAME,
)

def create_deepgram_stt():
    return deepgram.STT(
        api_key=DEEPGRAM_API_KEY,
        numerals=NUMERALS,
        punctuate=PUNCTUATE,
        smart_format=SMART_FORMAT,
        model=DEEPGRAM_MODEL_NAME,
        language=DEEPGRAM_LANGUAGE,
        enable_diarization=DIARIZE,
        endpointing_ms=ENDPOINTING,
        interim_results=INTERIM_RESULTS,
        profanity_filter=PROFANITY_FILTER,
    )