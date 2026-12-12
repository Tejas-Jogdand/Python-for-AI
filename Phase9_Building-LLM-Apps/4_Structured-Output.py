from pydantic import BaseModel
from typing import Literal


class TaskInfo(BaseModel):
    title: str
    priority: Literal["low", "medium", "high"]
    estimated_hours: float
    tags: list[str]

task = TaskInfo(
    title="Learn RAG",
    priority="high",
    estimated_hours=3,
    tags=["AI", "RAG"]
)

print(type(task))
print(task)

#pydantic useful methods

print(task.model_dump())      #Converts the Pydantic object into a Python dictionary.
print(task.model_dump_json(indent=4))  #Converts the object into a JSON string.

json_data = """
{
    "title": "Learn RAG",
    "priority": "high",
    "estimated_hours": 3,
    "tags": ["AI", "RAG"]
}
"""

task = TaskInfo.model_validate_json(json_data)  #Takes a JSON string, parses it and validates it against the model.
print(task) 
print(task.title)


print(TaskInfo.model_json_schema())   #Generates a JSON Schema describing the expected structure.