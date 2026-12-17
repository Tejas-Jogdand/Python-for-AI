from memory import AgentState
from planner import create_plan
from decision_engine import get_next_decision

state = AgentState(
    "Calculate 100 multiplied by 5, then add 50."
)

plan = create_plan(state.task)

print("Plan:", plan.steps)

# Decision 1
decision = get_next_decision(state)
print("\nDecision 1:", decision.model_dump())

# Simulate first tool execution
state.tool_results.append(500)
state.step_count += 1

# Decision 2
decision = get_next_decision(state)
print("\nDecision 2:", decision.model_dump())

# Simulate second tool execution
state.tool_results.append(550)
state.step_count += 1

# Decision 3
decision = get_next_decision(state)
print("\nDecision 3:", decision.model_dump())