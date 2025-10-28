import os
from dotenv import load_dotenv

load_dotenv()

# SPEECHIFY 
# API KEY
SPEECHIFY_API_KEY=os.getenv("SPEECHIFY_API_KEY")
# Voice ID
SPEECHIFY_VOICE_ID = "priya"
# Model ID
SPEECHIFY_MODEL_ID = "simba-multilingual"