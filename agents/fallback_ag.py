from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from typing import Literal, Annotated
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from prompts.fallback_sp import FALLBACK_PROMPT_TEMPLATE

# Fallback Schema Definition
class FallbackSchema(TypedDict):
    intent: Annotated[
        Literal["Positive", "Negative", "Neutral"],
        Field(
            ...,
            description="Classified intent: Positive for agreement/approval/openness, Negative for disapproval/rejection/disinterest, Neutral for undecided/unclear/irrelevant responses"
        )
    ]


# Fallback Agent
class FallbackAgent(Agent):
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
            content=FALLBACK_PROMPT_TEMPLATE
        )
        # User Prompt
        usr_msg_data = f"Question: मैं एडमिशन ऑफिस से बात कर रही हूँ। क्या मैं आगे बताऊँ?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=FallbackSchema,
        )
        json_response: FallbackSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        intent = json_response['intent']

        self.session.say(
            text="ठीक है, कॉल उठाने के लिए धन्यवाद। आपका दिन शुभ हो!",
            allow_interruptions=True
        )