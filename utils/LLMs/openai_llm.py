# Core Python
import json
import logging
from typing import Any, Type, Optional

# LiveKit
from livekit.plugins import openai
from livekit.agents import ChatContext

# Configs
from configs.llm_cf import (
    # OPENAI
    OPENAI_API_KEY,
    OPENAI_MODEL_NAME,
    # Model Configs
    TEMPERATURE
)

# OPENAI 
async def openai_llm_call(
    chat_ctx: ChatContext,
    response_schema: Type[Any],
    temperature: Optional[float] = TEMPERATURE
):
    try:
        llm = openai.LLM(
            model=OPENAI_MODEL_NAME,
            api_key=OPENAI_API_KEY
        )
        response = ""
        async with llm.chat(
            chat_ctx=chat_ctx,
            response_format=response_schema,
            extra_kwargs={
                'temperature': temperature
            }
        ) as stream: 
            async for chunk in stream:
                if chunk.delta:
                    response += chunk.delta.content
        return json.loads(response)
    except Exception as e:
        logging.info(f"OPENAI Error: {e}")