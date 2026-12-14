from livekit.plugins import speechmatics
from configs.stt_cf import SPEECHMATICS_API_KEY, SPEECHMATICS_MODEL_NAME, LANGUAGE


def create_speechmatics_stt():
    return speechmatics.STT(
        api_key=SPEECHMATICS_API_KEY,
        model=SPEECHMATICS_MODEL_NAME,
        language=LANGUAGE,
    )
