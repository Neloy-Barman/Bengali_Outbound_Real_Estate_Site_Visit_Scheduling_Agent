# Core Python
import logging
from pydantic import Field
from pydantic_core import from_json
from typing import Literal, Annotated
from typing_extensions import TypedDict

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.course_ag import CourseAgent

# Prompt
from prompts.fallback_sp import FALLBACK_PROMPT_TEMPLATE

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context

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
        self.retry_count = 0
    
    async def on_enter(self):
        logging.info("Fallback Agent Triggered...")
        return await super().on_enter()
    
    async def on_user_turn_completed(self, turn_ctx, new_message):
        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        question = f"मैं एडमिशन ऑफिस से बात कर रही हूँ। क्या मैं आगे बताऊँ?"
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=FALLBACK_PROMPT_TEMPLATE,
            question=question,
            answer=answer
        )
        
        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=FallbackSchema,
        )
        json_response: FallbackSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        intent = json_response['intent']
        if intent == "Positive":
            self.session.say(
                text="अच्छा, आप कौन-सा कोर्स करना चाहते हैं?"
            )
            return self.session.update_agent(
                agent=CourseAgent()
            )
        elif intent == "Negative":
            self.session.say(
                text="ठीक है, कॉल उठाने के लिए धन्यवाद। आपका दिन शुभ हो!"
            )
            return self.session.shutdown(drain=True)
        else:
            self.retry_count += 1
            if self.retry_count > 1:
                self.session.say(
                    text="ठीक है, कॉल उठाने के लिए धन्यवाद। आपका दिन शुभ हो!"
                )
                return self.session.shutdown(drain=True)
            else:
                self.session.say(
                    text="कृपया बताएं, क्या मैं बातचीत आगे बढ़ाऊँ?"
                )