from schemas import TaskPlan
from prompts import PLANNER_PROMPT
# from model import generate_response

#testing 
def create_plan(task: str) -> TaskPlan:

    return TaskPlan(
        goal=task,
        steps=[
            "Multiply 100 by 5",
            "Add 50 to the multiplication result",
            "Return the final answer"
        ]
    )

#LLM makes plan 
# def create_plan(task: str, generator) -> TaskPlan:

#     messages = [
#         {
#             "role": "system",
#             "content": PLANNER_PROMPT
#         },
#         {
#             "role": "user",
#             "content": task
#         }
#     ]

#     raw_response = generate_response(generator, messages)

#     return TaskPlan.model_validate_json(raw_response)