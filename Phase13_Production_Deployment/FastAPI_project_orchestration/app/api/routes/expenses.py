from fastapi import (
    APIRouter,
    HTTPException,
    status
)

from app.schemas.expenses import (
    ChatRequest,
    ChatResponse,
    ApprovalRequest
)

from app.services.expense_service import (
    start_expense_chat,
    resume_expense_workflow,
    WorkflowNotFound,
    ApprovalNotPending
)


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    return await start_expense_chat(
        request.message
    )


@router.post(
    "/approve",
    response_model=ChatResponse
)
async def approve(request: ApprovalRequest):

    try:

        return await resume_expense_workflow(
            thread_id=request.thread_id,
            approved=request.approved
        )

    except WorkflowNotFound:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense workflow not found"
        )

    except ApprovalNotPending:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No pending approval"
        )