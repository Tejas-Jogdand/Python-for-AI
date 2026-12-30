from uuid import uuid4

from langchain_core.messages import HumanMessage
from langgraph.types import Command

from app.agent.graph import graph

from app.schemas.expenses import (
    ChatResponse,
    ApprovalDetails
)


class WorkflowNotFound(Exception):
    pass


class ApprovalNotPending(Exception):
    pass


def get_config(thread_id: str):
    return {
        "configurable": {
            "thread_id": thread_id
        }
    }


def format_graph_result(result, thread_id: str):

    interrupts = result.get("__interrupt__", [])

    # Workflow paused for human approval
    if interrupts:

        approval_data = interrupts[0].value

        return ChatResponse(
            thread_id=thread_id,
            status="pending_approval",
            approval=ApprovalDetails.model_validate(
                approval_data
            )
        )

    # Workflow completed
    messages = result.get("messages", [])

    if not messages:
        raise RuntimeError("Agent returned no messages")

    return ChatResponse(
        thread_id=thread_id,
        status="completed",
        message=messages[-1].content
    )


async def start_expense_chat(message: str):

    thread_id = str(uuid4())

    config = get_config(thread_id)

    result = await graph.ainvoke(
        {
            "messages": [
                HumanMessage(content=message)
            ],
            "approved": False
        },
        config=config
    )

    return format_graph_result(
        result,
        thread_id
    )


async def resume_expense_workflow(
    thread_id: str,
    approved: bool
):

    config = get_config(thread_id)

    snapshot = await graph.aget_state(config)

    if not snapshot.values:
        raise WorkflowNotFound()

    if not snapshot.interrupts:
        raise ApprovalNotPending()

    result = await graph.ainvoke(
        Command(resume=approved),
        config=config
    )

    return format_graph_result(
        result,
        thread_id
    )