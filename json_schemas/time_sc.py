# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated


# Time Schema Definition
class TimeSchema(TypedDict):
    sentiment: Annotated[
        Literal[
            "Positive",
            "Neutral",
            "Negative",
        ],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling",
        ),
    ]
    time: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted time in HH:MM AM/PM format. Convert past times to next day if unambiguous. Use default mappings for vague qualifiers (morning=10:00 AM, afternoon=04:00 PM, evening=06:00 PM, night=08:00 PM). Prefer PM for ambiguous times. Return earliest future time if multiple, or None if no valid future time can be determined.",
        ),
    ]
