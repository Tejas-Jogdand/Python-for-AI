from tools import TOOLS
import json
from sample import JSON_Call_1, JSON_Call_2, JSON_Call_3

tool_request = json.loads(JSON_Call_2)

tool_name = tool_request["tool_name"]
arguments = tool_request["arguments"]

if tool_name not in TOOLS:
    raise ValueError("Unknown tool requested")

result = TOOLS[tool_name](**arguments)

print(result)