from dataclasses import dataclass

@dataclass
class UserSessionInfo:
    name: str
    call_hangup: bool = False
    follow_up_date: str = ''
    follow_up_time: str = ''
    advisor_guidance: str = 'No'
    silence_retry: int = 0
    current_stage: str = "welcome"