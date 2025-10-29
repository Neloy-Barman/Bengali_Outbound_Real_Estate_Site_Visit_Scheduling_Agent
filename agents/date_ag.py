# Core Python
from datetime import date
from pydantic import Field
from pydantic_core import from_json
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.time_ag import TimeAgent

# Prompt
from prompts.date_sp import DATE_PROMPT_TEMPLATE 

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context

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
        
        # Generation of Temporary Chat Context
        # Question
        question = "आपके लिए किस दिन कॉल करना सुविधाजनक रहेगा?"
        # Answer
        answer = usr_msg
        # Today's Date
        today = date.today().strftime("%Y/%m/%d")
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=DATE_PROMPT_TEMPLATE.format(today=today),
            question=question,
            answer=answer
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