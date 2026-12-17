class AgentMemory:

    def __init__(self):
        self.messages = []

    def add(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })

    def get_history(self):
        return self.messages


class AgentState:

    def __init__(self, task):
        self.task = task
        self.step_count = 0
        self.tool_results = []
        self.status = "in_progress"