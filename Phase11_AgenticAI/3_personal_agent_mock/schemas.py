from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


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
