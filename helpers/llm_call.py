from configs.llm_cf import OPENAI_API_KEY
from livekit.plugins import openai
from livekit.agents import ChatContext
from typing import Any, Type, Optional

async def llm_node(
    chat_ctx: ChatContext,
    response_schema: Type[Any],
    temperature: Optional[float] = 0.6
):
    llm = openai.LLM(
        model='gpt-4o-mini',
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
    
    return response