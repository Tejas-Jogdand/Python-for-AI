from state import MarketingState


def researcher(state: MarketingState):
    return {
        "research": (
            f"Research topic: {state['task']}. "
            "Focus on target audience, market needs and value proposition."
        )
    }


def writer(state: MarketingState):
    if state["review"] == "needs_revision":
        return {
            "draft": (
                "Revised campaign: Clear value proposition, "
                "audience benefits and a concrete example."
            ),
            "revision_count": state["revision_count"] + 1,
            "review": ""
        }

    return {
        "draft": (
            "Campaign draft: Introduce our product and its benefits. "
            "[TODO: add a concrete example]"
        )
    }


def reviewer(state: MarketingState):
    if "[TODO:" in state["draft"]:
        return {"review": "needs_revision"}

    return {"review": "approved"}



def supervisor(state: MarketingState):
    if not state["research"]:
        next_agent = "researcher"

    elif not state["draft"]:
        next_agent = "writer"

    elif (
        state["review"] == "needs_revision"
        and state["revision_count"] < 1
    ):
        next_agent = "writer"

    elif not state["review"]:
        next_agent = "reviewer"

    else:
        next_agent = "finish"

    return {"next": next_agent}