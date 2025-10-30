import os
from dotenv import load_dotenv

load_dotenv(".env")

TABLE_NAME=os.getenv("TABLE_NAME")
REGION=os.getenv("REGION")

POP_KEYS = ['call_hangup', 'silence_retry', 'current_stage']
