# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated


# PropertyPitch Schema Definition
class PropertyPitchSchema(TypedDict):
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
