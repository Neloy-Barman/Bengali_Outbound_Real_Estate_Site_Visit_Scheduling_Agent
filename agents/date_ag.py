from datetime import date
from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from agents.time_ag import TimeAgent
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated
from prompts.date_sp import DATE_PROMPT_TEMPLATE 

# Date Schema Definition
class DateSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling"
        )
    ]
    date: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted date in YYYY/MM/DD format if specific date is mentioned, None if no date found, date before today, or only temporal qualifiers without specific date"
        )
    ]
    
# Date Agent
class DateAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Context
        chat_ctx = ChatContext()

        # Today's Date
        today = date.today().strftime("%Y/%m/%d")

        # System Prompt
        chat_ctx.add_message(  
            role='system',
            content=DATE_PROMPT_TEMPLATE.format(today=today)
        )
        # User Prompt
        usr_msg_data = f"Question: आपके लिए किस दिन कॉल करना सुविधाजनक रहेगा?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=DateSchema,
        )
        json_response: DateSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        sentiment, date_ = json_response['sentiment'], json_response['date']

        self.session.say(
            text="और किस समय कॉल करना आपके लिए ठीक रहेगा?"
        )
        return self.session.update_agent(
            agent=TimeAgent()
        )