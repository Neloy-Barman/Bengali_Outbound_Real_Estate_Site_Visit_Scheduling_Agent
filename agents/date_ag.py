# Core Python
import logging
from datetime import date

# LIVEKIT
from livekit.agents import Agent

# Agents
from agents.time_ag import TimeAgent

# Utilities
from utils.LLMs.groq_llm import groq_llm_call

# from utils.LLMs.openai_llm import openai_llm_call
from utils.others.date_utils import get_two_random_bengali_dates

# Prompt
from prompts.date_sp import DATE_PROMPT_TEMPLATE

# Schema
from json_schemas.date_sc import DateSchema

# Helpers
from helpers.context_gen import generate_chat_context

# Pre-defined Queries and responses
from predefined_qrs import QUERIES, RESPONSES

# Variables
from configs.livekit_cf import MAX_RETRY_COUNT


# Date Agent
class DateAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
        self.retry_count = 0

    async def on_enter(self):
        logging.info("Date Agent Triggered...")
        self.session.userdata.current_stage = "date"
        return await super().on_enter()

    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        question = QUERIES["date"]["prompt"]
        # Answer
        answer = usr_msg
        # Today's Date
        today = date.today().strftime("%Y/%m/%d")
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=DATE_PROMPT_TEMPLATE.format(today=today),
            question=question,
            answer=answer,
        )

        # LLM Response Generation
        json_response = await groq_llm_call(
            chat_ctx=chat_ctx,
            response_schema=DateSchema,
        )
        logging.info(f"JSON Response: {json_response}")
        sentiment, date_ = json_response["sentiment"], json_response["date"]

        if sentiment == "Negative":
            # self.session.userdata.follow_up_date = ""
            # self.session.userdata.follow_up_time = ""
            self.session.say(
                text=RESPONSES["negative"],
            )
            return self.session.shutdown(
                drain=True,
            )
        if date_ != None:
            self.session.userdata.follow_up_date = date_
            self.session.userdata.silence_retry = 0
            self.session.say(
                text=QUERIES["time"]["prompt"],
            )
            return self.session.update_agent(
                agent=TimeAgent(),
            )
        else:
            self.retry_count = self.session.userdata.silence_retry + 1
            if self.retry_count > MAX_RETRY_COUNT:
                self.session.say(text=RESPONSES["negative"])
                return self.session.shutdown(drain=True)
            else:
                date_1, date_2 = get_two_random_bengali_dates()
                retry_prompt = QUERIES["date"]["retry_prompt"].format(
                    date_1=date_1,
                    date_2=date_2,
                )
                self.session.say(text=retry_prompt)
