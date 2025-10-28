import os
from livekit import agents
from dataclasses import dataclass
from livekit.plugins import silero, noise_cancellation
from livekit.agents import AgentSession, RoomInputOptions
from livekit.plugins.turn_detector.multilingual import MultilingualModel
from config import (
    LIVEKIT_URL, 
    LIVEKIT_API_KEY, 
    LIVEKIT_API_SECRET
)
from utils.STT import stt
from utils.TTS import tts
from agents.intent_ag import IntentDetectorAgent

# Setting Up LiveKit
os.environ["LIVEKIT_URL"] = LIVEKIT_URL
os.environ["LIVEKIT_API_KEY"] = LIVEKIT_API_KEY
os.environ["LIVEKIT_API_SECRET"] = LIVEKIT_API_SECRET

@dataclass
class UserSessionInfo:
    name: str
    call_hangup: bool = False
    follow_up_date: str = ''
    follow_up_time: str = ''
    advisor_guidance: str = 'No'
    
# Initializing Session User Data
session_info = UserSessionInfo(
    name="Neloy"
)

async def entrypoint(ctx: agents.JobContext):
    session = AgentSession[UserSessionInfo](
        stt=stt,
        tts=tts,
        turn_detection="stt",
        vad=silero.VAD.load(),
        # turn_detection=MultilingualModel(),
        userdata=session_info,
        allow_interruptions=True,
    )

    await session.start(     
        room=ctx.room,
        agent=IntentDetectorAgent(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVCTelephony()
        ),
    )
    print(f"Session User Data: {session.userdata}")
    
if __name__ == "__main__":
    agents.cli.run_app(
        opts=agents.WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )