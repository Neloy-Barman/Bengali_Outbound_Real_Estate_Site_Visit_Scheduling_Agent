import os
from dotenv import load_dotenv

load_dotenv()

# OPENAI
# API KEY
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

# LLM Configurations
TEMP = 0.6