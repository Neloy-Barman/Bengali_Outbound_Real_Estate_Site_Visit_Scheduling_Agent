# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated


# Guidance Schema Definition
class GuidanceSchema(TypedDict):
    sentiment: Annotated[
        Literal[
            "Positive",
            "Neutral",
            "Negative",
        ],
        Field(
            ...,
            description="Classified sentiment: Positive, Neutral, or Negative",
        ),
    ]
