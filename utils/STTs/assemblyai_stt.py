from livekit.plugins import assemblyai
from configs.stt_cf import (
    ASSEMBLYAI_API_KEY
)

def create_assemblyai_stt():
    return assemblyai.STT(
        api_key=ASSEMBLYAI_API_KEY
    )
