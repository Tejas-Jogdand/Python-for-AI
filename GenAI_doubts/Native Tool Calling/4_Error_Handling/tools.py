from langchain.tools import tool
from pydantic import BaseModel, Field


class NumberInput(BaseModel):
    a: float = Field(
        description="The first number"
    )

    b: float = Field(
        description="The second number"
    )


@tool(args_schema=NumberInput)
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return their product."""

    return a * b

@tool(args_schema=NumberInput)
def add(a: float, b: float) -> float:
    """Add two numbers and return their sum."""

    return a + b

@tool(args_schema=NumberInput)
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number."""

    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b

TOOLS = [multiply, add, divide]