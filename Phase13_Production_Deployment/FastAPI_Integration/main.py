from uuid import uuid4

from fastapi import FastAPI, HTTPException, status
from langchain_core.messages import HumanMessage

from graph import graph
from schemas import ChatRequest, ChatResponse, ApprovalRequest

from langgraph.types import Command


app = FastAPI(
    title="AI Expense Management API",
    version="1.0.0"
)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post(
    "/expenses/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    # Create a new conversation ID if needed
    thread_id = request.thread_id or str(uuid4())

    # LangGraph uses this ID to locate saved state
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:

        result = await graph.ainvoke(
            {
                "messages": [
                    HumanMessage(content=request.message)
                ],
                "approved": False
            },
            config=config
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail="The expense agent could not process the request."
        ) from exc

    # Check whether LangGraph paused for approval
    interrupts = result.get("__interrupt__", [])

    if interrupts:

        approval_details = interrupts[0].value

        return ChatResponse(
            thread_id=thread_id,
            status="pending_approval",
            approval=approval_details
        )

    # Otherwise, return the final response
    final_message = result["messages"][-1].content

    return ChatResponse(
        thread_id=thread_id,
        status="completed",
        message=final_message
    )


@app.post("/expenses/approve")
async def approve_expense(request: ApprovalRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    # 1. Retrieve the saved graph state
    snapshot = await graph.aget_state(config)

    # 2. Check whether this thread exists
    if not snapshot.values:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense workflow not found"
        )

    # 3. Check whether approval is actually pending
    if not snapshot.interrupts:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No pending approval for this workflow"
        )

    # 4. Resume the interrupted graph
    try:

        result = await graph.ainvoke(
            Command(resume=request.approved),
            config=config
        )

    except Exception as exc:

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not resume expense workflow"
        ) from exc

    # 5. Check if another interruption occurred
    interrupts = result.get("__interrupt__", [])

    if interrupts:

        return {
            "thread_id": request.thread_id,
            "status": "pending_approval",
            "approval": interrupts[0].value
        }

    # 6. Return final response
    return {
        "thread_id": request.thread_id,
        "status": "completed",
        "message": result["messages"][-1].content
    }