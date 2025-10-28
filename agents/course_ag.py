from pydantic import Field
from livekit.agents import (
    Agent,
    ChatContext
)
from pydantic_core import from_json
from helpers.llm_call import llm_node
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated
from agents.guidance_ag import GuidanceAgent
from prompts.course_sp import COURSE_PROMPT_TEMPLATE

# Course Schema Definition
class CourseSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment: Positive, Neutral, or Negative"
        )
    ]
    course: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted course information. Format: 'degree_name in course_name' for combined mentions, 'degree_name' for degree only, 'course_name' for course only, or None if no course/degree is mentioned"
        )
    ]
    
# Course Agent
class CourseAgent(Agent):
    def __init__(self):
        super().__init__(instructions="")
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Context
        chat_ctx = ChatContext()

        # System Prompt
        chat_ctx.add_message(  
            role='system',
            content=COURSE_PROMPT_TEMPLATE
        )
        # User Prompt
        usr_msg_data = f"Question: अच्छा, आप कौन-सा कोर्स करना चाहते हैं?\nUser Reply: {usr_msg}"
        chat_ctx.add_message(
            role='user',
            content=usr_msg_data
        )

        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=CourseSchema,
        )
        json_response: CourseSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        sentiment, course = json_response['sentiment'], json_response['course']

        self.session.say(
            text="क्या आप चाहेंगे कि मैं आपको हमारी एडमिशन टीम से कनेक्ट कर दूँ?"
        )
        return self.session.update_agent(
            agent=GuidanceAgent()
        )