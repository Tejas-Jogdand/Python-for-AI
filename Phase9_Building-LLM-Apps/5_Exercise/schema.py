from typing import Literal
from pydantic import BaseModel, ValidationError


class TaskInfo(BaseModel):
    title: str
    priority: Literal["low","medium","High"]
    estimated_hours: float
    tags: list[str]

def schema_validator(reply):
    try:
        task = TaskInfo.model_validate_json(reply)
        return task
    except ValidationError as error:
        print("Invalid model output:")
        print(error)
        return None