import os
from dotenv import load_dotenv

load_dotenv(".env")


# GLOBAL Configs
LANGUAGE = "bn"

# SPEECHIFY
# API KEY
SPEECHIFY_API_KEY = os.getenv("SPEECHIFY_API_KEY")
# Voice ID
SPEECHIFY_VOICE_ID = "koel"
# Model ID
SPEECHIFY_MODEL_ID = "simba-3.5"


# CARTESIA
# API KEY
CARTESIA_API_KEY = os.getenv("CARTESIA_API_KEY")
# Voice ID
CARTESIA_VOICE_ID = "9c35520a-73f9-4c9e-b6c6-69027a3819bd"
# Model ID
CARTESIA_MODEL_ID = "sonic-3"
# Sample Rate
# SAMPLE_RATE =
