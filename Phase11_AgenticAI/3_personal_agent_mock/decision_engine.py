from schemas import AgentDecision


def get_next_decision(state):

    if state.step_count == 0:

        return AgentDecision(
            action="tool_call",
            tool_name="multiply_numbers",
            arguments={
                "a": 100,
                "b": 5
            }
        )

    elif state.step_count == 1:

        subtotal = state.tool_results[-1]

        return AgentDecision(
            action="tool_call",
            tool_name="add_numbers",
            arguments={
                "a": subtotal,
                "b": 50
            }
        )

    else:

        total = state.tool_results[-1]

        return AgentDecision(
            action="final_answer",
            content=f"The total cost is {total}."
        )