# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated


# Date Schema Definition
class DateSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling",
        ),
    ]
    date: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted date in YYYY/MM/DD format if specific date is mentioned, None if no date found, date before today, or only temporal qualifiers without specific date",
        ),
    ]
