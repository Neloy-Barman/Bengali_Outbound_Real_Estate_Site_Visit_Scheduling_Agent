# LIVEKIT
from livekit.agents import ChatContext

def generate_chat_context(
        SYSTEM_PROMPT: str,
        question: str,
        answer: str 
):
    # Generation of Temporary Context
    chat_ctx = ChatContext()

    # System Prompt
    chat_ctx.add_message(  
        role='system',
        content=SYSTEM_PROMPT
    )
    # User Message
    usr_msg_data = f"Question: {question}\nUser Reply: {answer}"
    chat_ctx.add_message(
        role='user',
        content=usr_msg_data
    )
    return chat_ctx