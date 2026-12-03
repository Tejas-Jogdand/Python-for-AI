
class AIAssistant:

    def __init__(self, name:str, model:str) -> None:
        self.name = name
        self.model = model
        self._conversation_history:list[dict[str,str]] = []


    def add_message(self, role:str, content:str) -> None:
        self._conversation_history.append({
            "role":role,
            "content":content
            })
        return None 

    def get_history(self) -> list[dict[str,str]]:
        return [message.copy() for message in self._conversation_history]
    
    def reset(self) -> None:
        self._conversation_history.clear()
        return None

    def get_info(self) -> dict[str, str]:
        return {
            "name":self.name,
            "model":self.model
            }


assistant = AIAssistant("Chatgpt", "gpt4o")
assistant.add_message("user", "Explain Python OOP")

assistant.add_message(
    "assistant",
    "OOP organises code around objects."
)

print(assistant.get_history())
assistant.reset()

print(assistant.get_history())
print(assistant.get_info())