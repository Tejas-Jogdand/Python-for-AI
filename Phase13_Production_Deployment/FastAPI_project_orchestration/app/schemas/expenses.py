from typing import Any, Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)


class ApprovalRequest(BaseModel):
    thread_id: str = Field(min_length=1)
    approved: bool


class ApprovalDetails(BaseModel):
    message: str
    amount: float
    description: str


class ChatResponse(BaseModel):
    thread_id: str

    status: Literal[
        "pending_approval",
        "completed"
    ]

    message: str | None = None

    approval: ApprovalDetails | None = None