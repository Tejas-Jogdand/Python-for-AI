from langchain_core.tools import tool


@tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@tool
def submit_expense(amount: float, description: str) -> str:
    """Submit an expense after human approval."""

    # Simulated submission: no actual payment or external action.
    return (
        f"Expense submitted successfully. "
        f"Amount: ₹{amount:.2f}. "
        f"Description: {description}."
    )


TOOLS = [
    multiply_numbers,
    add_numbers,
    submit_expense
]