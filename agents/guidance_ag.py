# Core Python
from pydantic import Field
from pydantic_core import from_json
from typing import Literal, Annotated
from typing_extensions import TypedDict

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.date_ag import DateAgent

# Prompt
from prompts.agree_sp import AGREE_PROMPT_TEMPLATE

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context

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

        # Generation of Temporary Chat Context
        # Question
        question = f"क्या मैं आपको हमारी टीम से कनेक्ट कर दूँ?"
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=AGREE_PROMPT_TEMPLATE,
            question=question,
            answer=answer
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