class AIAssistant:

    provider = "OpenAI"  # Class attribute

    def __init__(self, name, model):
        self.name = name    # Instance attribute
        self.model = model  # Instance attribute


assistant1 = AIAssistant("Tejas AI", "Model A")
assistant2 = AIAssistant("Research AI", "Model B")

print(type(assistant1.name))
print(assistant2.name)

print(assistant1.provider)
print(assistant2.provider)

assistant1.provider = "Gemini"

print(assistant1.provider)
print(assistant2.provider)