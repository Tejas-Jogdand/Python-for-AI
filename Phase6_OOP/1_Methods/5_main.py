class AIAssistant:

    @staticmethod
    def validate_message(message):
        return isinstance(message, str) and len(message) > 0


print(AIAssistant.validate_message(""))