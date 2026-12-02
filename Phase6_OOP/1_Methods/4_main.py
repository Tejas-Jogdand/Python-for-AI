class AIAssistant:

    provider = "OpenAI"

    @classmethod
    def change_provider(cls, provider):
        cls.provider = provider


AIAssistant.change_provider("Another Provider")

print(AIAssistant.provider)