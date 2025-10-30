# Core Python
import json
import logging
from typing import Any, Type, Optional

# LiveKit
from livekit.plugins import groq
from livekit.agents import ChatContext

# Configs
from configs.llm_cf import (
    # GROQ
    GROQ_API_KEY,
    GROQ_MODEL_NAME,
    # Model Configs
    TEMPERATURE
)

# GROQ
async def groq_llm_call(
    chat_ctx: ChatContext,
    response_schema: Type[Any],
    temperature: Optional[float] = TEMPERATURE
):
    try:
        llm = groq.LLM(
            model=GROQ_MODEL_NAME,
            api_key=GROQ_API_KEY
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
        logging.info(f"GROQ Error: {e}")