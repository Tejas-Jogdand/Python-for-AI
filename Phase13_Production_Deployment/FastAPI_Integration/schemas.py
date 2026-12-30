from typing import Any, Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)

    thread_id: str | None = None


class ChatResponse(BaseModel):
    thread_id: str

    status: Literal[
        "pending_approval",
        "completed"
    ]

    message: str | None = None

    approval: dict[str, Any] | None = None


class ApprovalRequest(BaseModel):
    thread_id: str = Field(min_length=1)

    approved: bool