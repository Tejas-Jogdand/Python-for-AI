
from typing import Literal, Annotated, Union
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    TypeAdapter,
    ValidationError
)


class NumbersArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    a: float
    b: float


class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["tool_call"]
    tool_name: Literal["add_numbers", "multiply_numbers", "divide_numbers"]
    arguments: NumbersArgs


class FinalAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["final_answer"]
    content: str


AssistantDecision = Annotated[
    Union[ToolCall, FinalAnswer],
    Field(discriminator="action")
]

decision_adapter = TypeAdapter(AssistantDecision)


def validate_raw_json(raw_json: str):
    try:
        return decision_adapter.validate_json(raw_json)

    except ValidationError as error:
        print(f"Invalid model response:\n{error}")
        return None
