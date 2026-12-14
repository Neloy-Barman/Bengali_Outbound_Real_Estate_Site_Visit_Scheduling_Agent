# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated


# Intent Detection Schema Definition
class IntentDetectionSchema(TypedDict):
    intent: Annotated[
        Literal[
            "Positive",
            "Negative",
            "Not_Interested",
            "Others",
        ],
        Field(
            ...,
            description="Classified intent: Positive for agreement/interest, Negative for disagreement, Not_Interested for lack of interest, Others for neutral or unclear intent",
        ),
    ]
