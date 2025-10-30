# Core Python
import logging

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.course_ag import CourseAgent

# Utilities
from utils.LLMs.groq_llm import groq_llm_call
from utils.LLMs.openai_llm import openai_llm_call

# Prompt
from prompts.fallback_sp import FALLBACK_PROMPT_TEMPLATE

# Schema
from json_schemas.fallback_sc import FallbackSchema

# Helpers
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import (
    QUERIES, 
    RESPONSES
)

# Variables
from configs.livekit_cf import MAX_RETRY_COUNT

# Fallback Agent
class FallbackAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
        self.retry_count = 0
        
    async def on_enter(self):
        logging.info("Fallback Agent Triggered...")
        self.session.userdata.current_stage = "fallback"
        return await super().on_enter()
    
    async def on_user_turn_completed(self, turn_ctx, new_message):
        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        question = QUERIES['fallback']['prompt']
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=FALLBACK_PROMPT_TEMPLATE,
            question=question,
            answer=answer
        )
        
        # LLM Response Generation
        json_response = await groq_llm_call(
            chat_ctx=chat_ctx,
            response_schema=FallbackSchema,
        )
        logging.info(f"JSON Response: {json_response}")
        intent = json_response['intent']
        if intent == "Positive":
            self.session.userdata.silence_retry = 0
            self.session.say(
                text=QUERIES['course']['prompt']
            )
            return self.session.update_agent(
                agent=CourseAgent()
            )
        elif intent == "Negative":
            self.session.say(
                text=RESPONSES['negative']
            )
            return self.session.shutdown(drain=True)
        else:
            self.retry_count += 1
            if self.retry_count > MAX_RETRY_COUNT:
                self.session.say(
                    text=RESPONSES['negative']
                )
                return self.session.shutdown(drain=True)
            else:
                self.session.say(
                    text=QUERIES['fallback']['retry_prompt']
                )