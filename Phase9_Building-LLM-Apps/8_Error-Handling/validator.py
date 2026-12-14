from pydantic import BaseModel, ConfigDict, ValidationError


class NumbersArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    a: float
    b: float


class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tool_name: str
    arguments: NumbersArgs


def validate_raw_json(raw_json: str) -> ToolCall | None:

    try:
        return ToolCall.model_validate_json(raw_json)

    except ValidationError as error:
        print(f"Invalid tool request:\n{error}")
        return None