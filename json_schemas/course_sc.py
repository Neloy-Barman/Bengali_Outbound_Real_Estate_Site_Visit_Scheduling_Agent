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