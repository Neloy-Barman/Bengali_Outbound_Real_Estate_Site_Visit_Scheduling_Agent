# Core Python
import logging

# LIVEKIT
from livekit.agents import Agent

# Agents
from agents.guidance_ag import GuidanceAgent

# Utilities
from utils.LLMs.groq_llm import groq_llm_call
from utils.LLMs.openai_llm import openai_llm_call

# Prompt
from prompts.property_pitch_sp import PROPERTY_PITCH_PROMPT_TEMPLATE

# Schema
from json_schemas.property_pitch_sc import PropertyPitchSchema

# Helpers
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import QUERIES, RESPONSES

# Variables
from configs.livekit_cf import MAX_RETRY_COUNT


# Property Pitch Agent
class PropertyPitchAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
        self.retry_count = 0

    async def on_enter(self):
        logging.info("Property Pitch Agent Triggered...")
        self.session.userdata.current_stage = "property_pitch"
        return await super().on_enter()

    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        question = QUERIES["property_pitch"]["prompt"]
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=PROPERTY_PITCH_PROMPT_TEMPLATE,
            question=question,
            answer=answer,
        )

        # LLM Response Generation
        json_response = await groq_llm_call(
            chat_ctx=chat_ctx,
            response_schema=PropertyPitchSchema,
        )
        logging.info(f"JSON Response: {json_response}")
        sentiment = json_response["sentiment"]

        if sentiment == "Positive":
            self.session.userdata.property_pitch = "Interested"
            self.session.userdata.silence_retry = 0
            await self.session.say(
                text=QUERIES["guidance_choice"]["prompt"],
            )
            return self.session.update_agent(
                agent=GuidanceAgent(),
            )
        elif sentiment == "Negative":
            # # Saving 3 HorseMen to empty
            # self.session.userdata.advisor_guidance = ""
            # self.session.userdata.follow_up_time = ""
            # self.session.userdata.follow_up_date = ""
            self.session.userdata.property_pitch = "Not Interested"
            self.session.say(
                text=RESPONSES["negative"],
            )
            return self.session.shutdown(drain=True)
        else:
            self.retry_count = self.session.userdata.silence_retry + 1
            # self.session.userdata.silence_retry += 1
            if self.retry_count > MAX_RETRY_COUNT:
                self.session.say(
                    text=RESPONSES["negative"],
                )
                return self.session.shutdown(
                    drain=True,
                )
            else:
                self.session.say(
                    text=QUERIES["property_pitch"]["retry_prompt"],
                )
