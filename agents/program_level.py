from livekit.agents import (
    Agent,
    ChatContext
)

# Intent Detector Agent
class ProgramLevel(Agent):
    def __init__(self):
        self.initial_prompt = "I want to know what course do you want to do?"
        super().__init__(instructions="")