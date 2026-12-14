import os
from dotenv import load_dotenv

load_dotenv(".env")

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
AGENT_NAME = os.getenv("AGENT_NAME")

# Variables
# TURN_DETECTION = "stt"
TURN_DETECTION = "vad"
USER_TIMEOUT = 8
MAX_RETRY_COUNT = 2
ALLOW_INTERRUPTIONS = True
