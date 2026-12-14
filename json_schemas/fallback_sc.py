# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Literal, Annotated


# Fallback Schema Definition
class FallbackSchema(TypedDict):
    intent: Annotated[
        Literal["Positive", "Negative", "Neutral"],
        Field(
            ...,
            description="Classified intent: Positive for agreement/approval/openness, Negative for disapproval/rejection/disinterest, Neutral for undecided/unclear/irrelevant responses",
        ),
    ]
