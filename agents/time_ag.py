# Core Python
import logging
from datetime import datetime

# LIVEKIT 
from livekit.agents import Agent

# Prompt
from prompts.time_sp import TIME_PROMPT_TEMPLATE

# Schema
from json_schemas.time_sc import TimeSchema

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import (
    QUERIES, 
    RESPONSES
)

# Variables
from configs.livekit_cf import MAX_RETRY_COUNT
    
# Time Agent
class TimeAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Current Time
        current_time = datetime.now().strftime("%H:%M:S")
        # Question
        question = QUERIES['time']['prompt']
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=TIME_PROMPT_TEMPLATE.format(current_time=current_time),
            question=question,
            answer=answer
        )
        
        # LLM Response Generation
        json_response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=TimeSchema,
        )
        logging.info(f"JSON Response: {json_response}")
        sentiment, time = json_response['sentiment'], json_response['time']

        if sentiment == 'Negative':
            self.session.userdata.follow_up_time = ''
            self.session.say(
                text=RESPONSES['negative']
            )
            return self.session.shutdown(drain=True)
        if time != None:
            self.session.userdata.follow_up_time = time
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
                    text=QUERIES['time']['retry_prompt']
                )