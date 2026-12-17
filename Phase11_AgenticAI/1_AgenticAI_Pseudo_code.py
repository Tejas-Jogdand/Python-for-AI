def run_agent(user_task, max_steps=5):

    messages = [
        {"role": "user", "content": user_task}
    ]

    for step in range(max_steps):

        # Ask the LLM what to do next
        decision = call_llm(messages)

        if decision.action == "final_answer":
            return decision.content

        if decision.action == "tool_call":

            # Validate and execute the approved tool
            result = execute_tool(
                decision.tool_name,
                decision.arguments
            )

            # Give the result back to the LLM
            messages.append({
                "role": "tool",
                "content": str(result)
            })

    return "Maximum agent steps reached."