from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from typing import Literal, Annotated
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from agents.course_ag import CourseAgent
from prompts.intent_sp import INTENT_DETECTION_PROMPT

# Intent Detection Schema Definition
class IntentDetectionSchema(TypedDict):
    intent: Annotated[
        Literal["Positive", "Negative", "Not_Interested", "Others"],
        Field(
            ...,
            description="Classified intent: Positive for agreement/interest, Negative for disagreement, Not_Interested for lack of interest, Others for neutral or unclear intent",
        )
    ] 

# Intent Detector Agent
class IntentDetectorAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
        self.initial_prompt = "नमस्ते {name}, मैं Neotech Campus से बोल रही हूँ। क्या मैं आपसे ही बात कर रही हूँ?"
    
    async def on_enter(self):
        return self.session.say(
            text=f"{self.initial_prompt.replace('name', self.session.userdata.name)}"
        )
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Context
        chat_ctx = ChatContext()
        
        # System Prompt
        chat_ctx.add_message(  
            role='system',
            content=INTENT_DETECTION_PROMPT
        )
        # User Prompt
        name = self.session.userdata.name
        usr_msg_data = f"Question: नमस्ते {name}, मैं Neotech Campus से बोल रही हूँ। क्या मैं आपसे ही बात कर रही हूँ?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=IntentDetectionSchema,
        )
        json_response: IntentDetectionSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        intent = json_response['intent']
        if intent == 'Positive':
            self.session.userdata.call_hangup = True
            self.session.say(
                text="अच्छा, आप कौन-सा कोर्स करना चाहते हैं?"
            )
            return self.session.update_agent(
                agent=CourseAgent()
            )

            # self.session.shutdown()
            # self.session.update_agent(
            #     agent=ProgramLevel()
            # )
