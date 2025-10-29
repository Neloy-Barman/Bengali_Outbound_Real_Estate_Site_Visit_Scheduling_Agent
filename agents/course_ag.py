# Core Python
from pydantic import Field
from pydantic_core import from_json
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated

# LIVEKIT 
from livekit.agents import Agent

# Agents
from agents.guidance_ag import GuidanceAgent

# Prompt
from prompts.course_sp import COURSE_PROMPT_TEMPLATE

# Helpers
from helpers.llm_call import llm_node
from helpers.context_gen import generate_chat_context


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
        self.retry_count = 0
    
    async def on_user_turn_completed(self, turn_ctx, new_message):

        # User Message
        usr_msg = new_message.content[0]

        # Generation of Temporary Chat Context
        # Question
        question = f"अच्छा, आप कौन-सा कोर्स करना चाहते हैं?"
        # Answer
        answer = usr_msg
        chat_ctx = generate_chat_context(
            SYSTEM_PROMPT=COURSE_PROMPT_TEMPLATE,
            question=question,
            answer=answer
        )
        
        # LLM Response Generation
        response = await llm_node(
            chat_ctx=chat_ctx,
            response_schema=CourseSchema,
        )
        json_response: CourseSchema = from_json(response)
        print(f"JSON Response: {json_response}")
        sentiment, course = json_response['sentiment'], json_response['course']

        if sentiment == 'Negative':
            # Saving 4 HorseMen to empty
            self.session.userdata.course = ''
            self.session.userdata.advisor_guidance = ''
            self.session.userdata.follow_up_time = ''
            self.session.userdata.follow_up_date = ''
            self.session.say(
                text="ठीक है, आपसे बात करके अच्छा लगा। आपकी पढ़ाई और करियर के लिए शुभकामनाएँ, धन्यवाद!"
            )
            self.session.shutdown(drain=True)
        if course != 'None':
            self.session.userdata.course = course.capitalize()
            self.session.say(
                text="क्या आप चाहेंगे कि मैं आपको हमारी एडमिशन टीम से कनेक्ट कर दूँ?"
            )
            return self.session.update_agent(
                agent=GuidanceAgent()
            )
        else:
            self.retry_count += 1
            if self.retry_count > 1:
                self.session.say(
                    text="ठीक है, आपसे बात करके अच्छा लगा। आपकी पढ़ाई और करियर के लिए शुभकामनाएँ, धन्यवाद!"
                )
                return self.session.shutdown(drain=True)
            else:
                self.session.say(
                    text="कृपया बताइए, आप कौन-सा कोर्स करना चाहते हैं?"
                )
