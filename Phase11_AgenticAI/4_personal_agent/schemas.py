from typing import Literal, Annotated, Union
from pydantic import BaseModel, ConfigDict, Field, TypeAdapter


class AgentDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["tool_call", "final_answer"]

    tool_name: str | None = None

    arguments: dict = Field(default_factory=dict)

    content: str | None = None


class TaskPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    goal: str
    steps: list[str] = Field(min_length=1)



class NumbersArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    a: float
    b: float



class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["tool_call"]
    tool_name: Literal[
        "add_numbers",
        "multiply_numbers",
        "subtract_numbers"
    ]
    arguments: NumbersArgs



class FinalAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["final_answer"]
    content: str


AgentDecision = Annotated[
    Union[ToolCall, FinalAnswer],
    Field(discriminator="action")
]

decision_adapter = TypeAdapter(AgentDecision)