from schemas import TaskPlan


def create_plan(task: str) -> TaskPlan:

    return TaskPlan(
        goal=task,
        steps=[
            "Multiply 100 by 5",
            "Add 50 to the multiplication result",
            "Return the final answer"
        ]
    )