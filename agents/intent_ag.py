# Core Python
from pydantic import Field
from pydantic_core import from_json
from typing import Literal, Annotated
from typing_extensions import TypedDict

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.course_ag import CourseAgent
from agents.fallback_ag import FallbackAgent

# Prompt
from prompts.intent_sp import INTENT_DETECTION_PROMPT

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import (
    QUERIES, 
    RESPONSES
)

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
        self.initial_prompt=QUERIES['welcome']['prompt'] 

    async def on_enter(self):
        return self.session.say(
            text=self.initial_prompt.format(name=self.session.userdata.name)
        )
    
    async def on_user_turn_completed(self, turn_ctx, new_message):
        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        name = self.session.userdata.name
        question = QUERIES['welcome']['prompt'].format(name=name)
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=INTENT_DETECTION_PROMPT,
            question=question,
            answer=answer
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
            self.session.say(
                text=QUERIES['course']['prompt']
            )
            return self.session.update_agent(
                agent=CourseAgent()
            )
        elif intent == "Negative":
            self.session.say(
                text=RESPONSES['negative_acknowledgement']
            )
            return self.session.shutdown(drain=True)
        elif intent == "Not_Interested":
            self.session.say(
                text=RESPONSES['call_hangup']
            )
            return self.session.shutdown(drain=True)
        else:
            self.session.say(
                text=QUERIES['fallback']['prompt']
            )
            return self.session.update_agent(
                agent=FallbackAgent()
            )