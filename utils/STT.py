from livekit.plugins import deepgram
from configs.stt_cf import (
    DIARIZE,
    NUMERALS,
    PUNCTUATE,
    ENDPOINTING,
    SMART_FORMAT,
    INTERIM_RESULTS,
    DEEPGRAM_API_KEY,
    PROFANITY_FILTER,
    DEEPGRAM_LANGUAGE,
    DEEPGRAM_MODEL_NAME,
)

stt = deepgram.STT(
    numerals=NUMERALS,
    punctuate=PUNCTUATE,
    api_key=DEEPGRAM_API_KEY,
    smart_format=SMART_FORMAT,
    model=DEEPGRAM_MODEL_NAME,
    language=DEEPGRAM_LANGUAGE,
    enable_diarization=DIARIZE,
    endpointing_ms=ENDPOINTING,
    interim_results=INTERIM_RESULTS,
    profanity_filter=PROFANITY_FILTER,
)