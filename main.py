import logging
from livekit import agents
from livekit.plugins import silero, noise_cancellation
from livekit.agents import AgentSession, RoomInputOptions, AgentServer

# LIVEKIT Configuration Variables
from configs.livekit_cf import (
    AGENT_NAME,
    USER_TIMEOUT,
    TURN_DETECTION,
    MAX_RETRY_COUNT,
    ALLOW_INTERRUPTIONS,
)

# # Utils
# # STT
# from utils.STTs.aws_stt import create_aws_stt
# from utils.STTs.groq_stt import create_groq_stt
# from utils.STTs.deepgram_stt import create_deepgram_stt
# from utils.STTs.assemblyai_stt import create_assemblyai_stt
# from utils.STTs.cartesia_stt import create_cartesia_stt
from utils.STTs.speechmatics_stt import create_speechmatics_stt

# TTS
# from utils.TTSs.speechify_tts import create_speechify_tts
from utils.TTSs.cartesia_tts import create_cartesia_tts

# Agents
from agents.intent_ag import IntentDetectorAgent

# Events
from livekit.agents import (
    CloseEvent,
    UserStateChangedEvent,
    AgentStateChangedEvent,
    UserInputTranscribedEvent,
)

# Schemas
from utils.classes.usersession import UserSessionInfo

# Pre-defined Queries and responses
from predefined_qrs import QUERIES, RESPONSES

# UserDB Manager
from utils.aws.user_db_manager import UserDBManager

# Utils
from utils.others.logging_utils import setup_logging
from utils.others.date_utils import get_two_random_bengali_dates

# Initializing Session User Data
session_info = UserSessionInfo(
    mobile_number="123456",
    # name="Neloy",
    name="নিলয়",
)

server = AgentServer()


@server.rtc_session(
    agent_name=AGENT_NAME,
)
async def entrypoint(ctx: agents.JobContext):
    session = AgentSession[UserSessionInfo](
        stt=create_speechmatics_stt(),
        tts=create_cartesia_tts(),
        turn_detection=TURN_DETECTION,
        vad=silero.VAD.load(),
        userdata=session_info,
        user_away_timeout=USER_TIMEOUT,
        allow_interruptions=ALLOW_INTERRUPTIONS,
    )

    @session.on("user_input_transcribed")
    def on_user_input_transcribed(event: UserInputTranscribedEvent):
        # logging.info(f"Transcription Event: {event}")
        logging.info(
            f"User Transcription: {event.transcript}; Language: {event.language}"
        )

    @session.on("user_state_changed")
    def on_user_state_changed(event: UserStateChangedEvent):
        # logging.info(f"User State Event: {event.model_dump_json()}")
        # logging.info(f"Session: {session._closing}")
        closing = session._closing
        # Checking of session is getting closed or not
        if not closing:
            user_state = event.new_state
            # logging.info(f"New User State: {user_state}")
            if user_state == "away":
                session._user_state = "listening"
                logging.info("User is away.")
                # logging.info(f"User Session Data: {session.userdata}")
                session.userdata.silence_retry += 1
                if session.userdata.silence_retry > MAX_RETRY_COUNT:
                    session.say(text=RESPONSES["call_hangup"])
                    return session.shutdown(drain=True)
                else:
                    stage = session.userdata.current_stage
                    retry_prompt = QUERIES[stage]["retry_prompt"]
                    if stage == "welcome":
                        retry_prompt = retry_prompt.format(name=session.userdata.name)
                    elif stage == "date":
                        date_1, date_2 = get_two_random_bengali_dates()
                        retry_prompt = retry_prompt.format(date_1=date_1, date_2=date_2)
                    logging.info(
                        f"Current Stage: {stage}; Retry Prompt: {retry_prompt}"
                    )
                    session.say(text=retry_prompt)

    @session.on("close")
    def on_session_close(event: CloseEvent):

        # print(f"Close Event: {event}")
        logging.info(f"Session User Data: {session.userdata}")

        # # AWS Relatables
        # # ======================== START ====================================
        # response = UserDBManager().update_item(session_data=session.userdata)
        # logging.info(f"DB Updation Response: {response}")
        # # ======================== END ====================================

        # # Deleting the room
        # ctx.delete_room()
        # Shutting Down the Job Context
        ctx.shutdown(reason="Hangup Event Captured.")

    # @session.on("agent_false_interruption")
    # def on_agent_false_interruption(event: AgentFalseInterruptionEvent):
    #     print(f"False Interruption Event: {event}")
    #     print(f"Session User Data: {session.userdata}")

    # @session.on("agent_state_changed")
    # def on_agent_state_changed(event: AgentStateChangedEvent):
    #     # logging.info(f"Agent State Changed......")
    #     # logging.info(f"Agent State Changed Event: {event.model_dump_json()}")
    #     pass

    await session.start(
        room=ctx.room,
        agent=IntentDetectorAgent(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.NC(),
        ),
    )


if __name__ == "__main__":

    # Setup Logging
    setup_logging()

    agents.cli.run_app(
        server,
    )
