import logging

from tools import TOOLS
from sample import JSON_Call_1
from validator import validate_raw_json

logging.basicConfig(level=logging.INFO)


def main():

    tool_request = validate_raw_json(JSON_Call_1)

    if tool_request is None:
        return

    tool_name = tool_request.tool_name

    if tool_name not in TOOLS:
        logging.error("Unknown tool requested: %s", tool_name)
        return

    arguments = tool_request.arguments.model_dump()

    try:
        result = TOOLS[tool_name](**arguments)

        logging.info("Tool executed successfully")
        print("Result:", result)

    except Exception:
        logging.exception("Tool execution failed")


if __name__ == "__main__":
    main()