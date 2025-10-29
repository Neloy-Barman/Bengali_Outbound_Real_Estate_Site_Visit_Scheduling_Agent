import logging
from livekit import agents
from dataclasses import dataclass
from livekit.plugins import silero, noise_cancellation
from livekit.agents import AgentSession, RoomInputOptions

# LIVEKIT Configuration Variables
from configs.livekit_cf import (
    USER_TIMEOUT,
    SILENCE_RETRY,
    TURN_DETECTION,
)

# Utils
from utils.STT import create_stt
from utils.TTS import create_tts

# Agents
from agents.intent_ag import IntentDetectorAgent

# Events
from livekit.agents import (
    CloseEvent,
    UserStateChangedEvent,
    AgentStateChangedEvent
)

@dataclass
class UserSessionInfo:
    name: str
    call_hangup: bool = False
    follow_up_date: str = ''
    follow_up_time: str = ''
    advisor_guidance: str = 'No'
    silence_retry = 0
    
# Initializing Session User Data
session_info = UserSessionInfo(
    name="Neloy"
)

async def entrypoint(ctx: agents.JobContext):
    session = AgentSession[UserSessionInfo](
        stt=create_stt(),
        tts=create_tts(),
        turn_detection=TURN_DETECTION,
        vad=silero.VAD.load(),
        userdata=session_info,
        user_away_timeout=USER_TIMEOUT,
    )

    @session.on("agent_state_changed")
    def on_agent_state_changed(event: AgentStateChangedEvent):
        # logging.info(f"Agent State Changed......")
        # logging.info(f"Agent State Changed Event: {event.model_dump_json()}")
        pass

    @session.on("user_state_changed")
    def on_user_state_changed(event: UserStateChangedEvent):
        # logging.info(f"User State Event: {event.model_dump_json()}")
        user_state = event.new_state
        # logging.info(f"New User State: {user_state}")
        if user_state == "away":
            logging.info("User is away.")
            session.userdata.silence_retry += 1
            if session.userdata.silence_retry > SILENCE_RETRY:
                session.say(
                    text="ठीक है, कॉल उठाने के लिए धन्यवाद। आपका दिन शुभ हो!"
                )
                session.shutdown(drain=True)
            else:
                session.say(
                    text="कृपया बताइए, आप कौन-सा कोर्स करना चाहते हैं?"
                )
        
    # @session.on("agent_false_interruption")
    # def on_agent_false_interruption(event: AgentFalseInterruptionEvent):
    #     print(f"False Interruption Event: {event}")
    #     print(f"Session User Data: {session.userdata}")


    @session.on("close")
    def on_session_close(event: CloseEvent):
        print(f"Close Event: {event}")
        print(f"Session User Data: {session.userdata}")
        session.shutdown(drain=True)
        ctx.shutdown(reason="Hangup Event Captured.")
    


    await session.start(     
        room=ctx.room,
        agent=IntentDetectorAgent(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.NC()
        ),
    )


if __name__ == "__main__":
    agents.cli.run_app(
        opts=agents.WorkerOptions(
            entrypoint_fnc=entrypoint,

        )
    )
