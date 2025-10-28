from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from agents.date_ag import DateAgent
from typing import Literal, Annotated
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from prompts.agree_sp import AGREE_PROMPT_TEMPLATE

# Guidance Schema Definition
class GuidanceSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment: Positive, Neutral, or Negative"
        )
    ]

# Guidance Agent
class GuidanceAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Context
        chat_ctx = ChatContext()

        # System Prompt
        chat_ctx.add_message(  
            role='system',
            content=AGREE_PROMPT_TEMPLATE
        )
        # User Prompt
        usr_msg_data = f"Question: क्या मैं आपको हमारी टीम से कनेक्ट कर दूँ?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=GuidanceSchema,
        )
        json_response: GuidanceSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        sentiment = json_response['sentiment']

        self.session.say(
            text="आपके लिए किस दिन कॉल करना सुविधाजनक रहेगा?",
            allow_interruptions=True
        )
        return self.session.update_agent(
            agent=DateAgent()
        )