# Core Python
from pydantic import Field
from typing_extensions import TypedDict
from typing import Union, Literal, Annotated

# Course Schema Definition
class CourseSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment: Positive, Neutral, or Negative"
        )
    ]
    course: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted course information. Format: 'degree_name in course_name' for combined mentions, 'degree_name' for degree only, 'course_name' for course only, or None if no course/degree is mentioned"
        )
    ]

# Date Schema Definition
class DateSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling"
        )
    ]
    date: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted date in YYYY/MM/DD format if specific date is mentioned, None if no date found, date before today, or only temporal qualifiers without specific date"
        )
    ]

# Fallback Schema Definition
class FallbackSchema(TypedDict):
    intent: Annotated[
        Literal["Positive", "Negative", "Neutral"],
        Field(
            ...,
            description="Classified intent: Positive for agreement/approval/openness, Negative for disapproval/rejection/disinterest, Neutral for undecided/unclear/irrelevant responses"
        )
    ]

# Guidance Schema Definition
class GuidanceSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment: Positive, Neutral, or Negative"
        )
    ]

# Intent Detection Schema Definition
class IntentDetectionSchema(TypedDict):
    intent: Annotated[
        Literal["Positive", "Negative", "Not_Interested", "Others"],
        Field(
            ...,
            description="Classified intent: Positive for agreement/interest, Negative for disagreement, Not_Interested for lack of interest, Others for neutral or unclear intent",
        )
    ] 

# Time Schema Definition
class TimeSchema(TypedDict):
    sentiment: Annotated[
        Literal["Positive", "Neutral", "Negative"],
        Field(
            ...,
            description="Classified sentiment reflecting user's willingness toward scheduling: Positive for willing, Neutral for uncertain, Negative for unwilling"
        )
    ]
    time: Annotated[
        Union[str, None],
        Field(
            ...,
            description="Extracted time in HH:MM AM/PM format. Convert past times to next day if unambiguous. Use default mappings for vague qualifiers (morning=10:00 AM, afternoon=04:00 PM, evening=06:00 PM, night=08:00 PM). Prefer PM for ambiguous times. Return earliest future time if multiple, or None if no valid future time can be determined."
        )
    ]