from langchain.tools import tool
from pydantic import BaseModel, Field


class NumberInput(BaseModel):
    a: float = Field(description="First number")
    b: float = Field(description="Second number")


class ExpenseInput(BaseModel):
    amount: float = Field(
        gt=0,
        description="Final expense amount in INR"
    )

    description: str = Field(
        min_length=3,
        description="Description of the expense"
    )


@tool(args_schema=NumberInput)
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""

    return a * b


@tool(args_schema=NumberInput)
def add(a: float, b: float) -> float:
    """Add two numbers and return the result."""

    return a + b


@tool(args_schema=ExpenseInput)
def submit_expense(amount: float, description: str) -> str:
    """
    Submit an expense after human approval.

    This is a simulated submission tool.
    """

    return (
        f"Expense submitted successfully. "
        f"Amount: INR {amount:.2f}. "
        f"Description: {description}."
    )


TOOLS = [multiply, add, submit_expense]