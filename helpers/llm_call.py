# Core Python
import json
import logging
from typing import Any, Type, Optional

# LiveKit
from livekit.plugins import groq
from livekit.plugins import openai
from livekit.agents import ChatContext

# Configs
from configs.llm_cf import (
    # OPENAI
    OPENAI_API_KEY,
    OPENAI_MODEL_NAME,
    # GROQ
    GROQ_API_KEY,
    GROQ_MODEL_NAME,
    # Model Configs
    TEMPERATURE
)


# # OPENAI 
# async def llm_node(
#     chat_ctx: ChatContext,
#     response_schema: Type[Any],
#     temperature: Optional[float] = 0.6
# ):
#     llm = openai.LLM(
#         model='gpt-4o-mini',
#         api_key=OPENAI_API_KEY
#     )
#     response = ""
#     async with llm.chat(
#         chat_ctx=chat_ctx,
#         response_format=response_schema,
#         extra_kwargs={
#             'temperature': temperature
#         }
#     ) as stream: 
#         async for chunk in stream:
#             if chunk.delta:
#                 response += chunk.delta.content
    
#     return response


# Groq
async def llm_node(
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