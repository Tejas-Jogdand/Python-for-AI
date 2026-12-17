from memory import AgentMemory, AgentState
from planner import create_plan
from decision_engine import get_next_decision
from tool_executor import execute_tool


def run_agent(task: str, max_steps: int = 5):

    memory = AgentMemory()
    state = AgentState(task)

    memory.add("user", task)

    # Step 1: Create a plan
    plan = create_plan(task)

    memory.add(
        "assistant",
        f"Plan: {plan.steps}"
    )

    print("Agent started...")
    print("Plan:", plan.steps)

    # Step 2: Start the agent loop
    while state.step_count < max_steps:

        decision = get_next_decision(state)

        # Step 3: Check whether the task is completed
        if decision.action == "final_answer":

            state.status = "completed"

            memory.add(
                "assistant",
                decision.content
            )

            return {
                "answer": decision.content,
                "status": state.status,
                "steps": state.step_count,
                "tool_results": state.tool_results,
                "history": memory.get_history()
            }

        # Step 4: Execute requested tool
        if decision.action == "tool_call":

            try:
                result = execute_tool(
                    decision.tool_name,
                    decision.arguments
                )

                # Step 5: Update state and memory
                state.tool_results.append(result)
                state.step_count += 1

                memory.add(
                    "assistant",
                    f"Calling {decision.tool_name}"
                )

                memory.add(
                    "tool",
                    str(result)
                )

                print(
                    f"Executed {decision.tool_name}: {result}"
                )

            except Exception as error:

                state.status = "failed"

                memory.add(
                    "tool",
                    f"Tool execution failed: {error}"
                )

                return {
                    "answer": "Tool execution failed.",
                    "status": state.status,
                    "steps": state.step_count,
                    "tool_results": state.tool_results,
                    "history": memory.get_history()
                }

    # Step limit reached
    state.status = "max_steps_reached"

    return {
        "answer": "Maximum agent steps reached.",
        "status": state.status,
        "steps": state.step_count,
        "tool_results": state.tool_results,
        "history": memory.get_history()
    }