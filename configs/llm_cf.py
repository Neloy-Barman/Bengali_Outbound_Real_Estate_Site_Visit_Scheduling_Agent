import os
from dotenv import load_dotenv

load_dotenv(".env")

# OPENAI
# API KEY
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

# LLM Configurations
TEMP = 0.6