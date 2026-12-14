# Core Python
import logging

# LIVEKIT
from livekit.agents import Agent

# Agents
# from agents.course_ag import CourseAgent
from agents.fallback_ag import FallbackAgent
from agents.property_pitch_ag import PropertyPitchAgent

# Utilities
from utils.LLMs.groq_llm import groq_llm_call
from utils.LLMs.openai_llm import openai_llm_call

# Schema
from json_schemas.intent_detection_sc import IntentDetectionSchema

# Prompt
from prompts.intent_sp import INTENT_DETECTION_PROMPT

# Helpers
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import QUERIES, RESPONSES


# Intent Detector Agent
class IntentDetectorAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
        self.initial_prompt = QUERIES["welcome"]["prompt"]
        self.actions = {
            "Positive": {
                "text": QUERIES["property_pitch"]["prompt"],
                "action": lambda: self.session.update_agent(
                    agent=PropertyPitchAgent(),
                ),
            },
            "Negative": {
                "text": RESPONSES["negative_acknowledgement"],
                "action": lambda: self.session.shutdown(
                    drain=True,
                ),
            },
            "Not_Interested": {
                "text": RESPONSES["call_hangup"],
                "action": lambda: self.session.shutdown(
                    drain=True,
                ),
            },
            "Others": {
                "text": QUERIES["fallback"]["prompt"],
                "action": lambda: self.session.update_agent(
                    agent=FallbackAgent(),
                ),
            },
        }

    async def on_enter(self):
        logging.info("Intent Agent Triggered...")
        self.session.userdata.current_stage = "welcome"
        return self.session.say(
            text=self.initial_prompt.format(
                name=self.session.userdata.name,
            )
        )

    async def on_user_turn_completed(self, turn_ctx, new_message):
        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        name = self.session.userdata.name
        question = QUERIES["welcome"]["prompt"].format(name=name)
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=INTENT_DETECTION_PROMPT,
            question=question,
            answer=answer,
        )

        # LLM Response Generation
        json_response = await groq_llm_call(
            chat_ctx=chat_ctx,
            response_schema=IntentDetectionSchema,
        )
        logging.info(f"JSON Response: {json_response}")
        intent = json_response["intent"]
        # Choosen Intent
        chosen = self.actions.get(intent)

        # Executions
        self.session.say(
            text=chosen["text"],
        )
        self.session.userdata.silence_retry = 0

        return chosen["action"]()
