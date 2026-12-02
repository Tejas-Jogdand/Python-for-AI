class AIAssistant:

    def __init__(self, name, model):
        self.name = name
        self.model = model

    def respond(self, message):
        return f"{self.name} received: {message}"


assistant = AIAssistant("Tejas AI", "Model A")

print(assistant.name)
print(assistant.model)
print(assistant.respond("Hello"))