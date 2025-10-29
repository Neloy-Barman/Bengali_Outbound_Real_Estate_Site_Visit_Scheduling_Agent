import os
from dotenv import load_dotenv

load_dotenv(".env")

# OPENAI
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME='gpt-4o-mini'

# GROQ
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
GROQ_MODEL_NAME='meta-llama/llama-4-maverick-17b-128e-instruct'

# LLM Configurations
TEMPERATURE = 0.6