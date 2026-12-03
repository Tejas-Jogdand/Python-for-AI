# Optional values
# Sometimes a function might return a string or None

def get_model_name() -> str | None:
    return None

#Callable 
from collections.abc import Callable

def execute_tool(tool: Callable[[], str]) -> str: #accepts function with no parameter and returns str
    return tool()
