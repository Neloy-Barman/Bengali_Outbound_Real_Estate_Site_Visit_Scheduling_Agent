from datetime import datetime
from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated
from prompts.time_sp import TIME_PROMPT_TEMPLATE

# Time Schema Definition
class TimeSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling"
        )
    ]
    time: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted time in HH:MM AM/PM format. Convert past times to next day if unambiguous. Use default mappings for vague qualifiers (morning=10:00 AM, afternoon=04:00 PM, evening=06:00 PM, night=08:00 PM). Prefer PM for ambiguous times. Return earliest future time if multiple, or None if no valid future time can be determined."
        )
    ]
    
# Time Agent
class TimeAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Context
        chat_ctx = ChatContext()

        # Current Time
        current_time = datetime.now().strftime("%H:%M:S")

        # System Prompt
        chat_ctx.add_message(  
            role='system',
            content=TIME_PROMPT_TEMPLATE.format(current_time=current_time)
        )
        # User Prompt
        usr_msg_data = f"Question: और किस समय कॉल करना आपके लिए ठीक रहेगा?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=TimeSchema,
        )
        json_response: TimeSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        sentiment, time = json_response['sentiment'], json_response['time']

        self.session.say(
            text="हमारी एडमिशन टीम शीघ्र ही आपसे संपर्क करेगी। धन्यवाद और आपका दिन शुभ हो!"
        )