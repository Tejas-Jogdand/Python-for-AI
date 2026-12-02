class AIAssistant:
    history = [] #Shared instance variable

    # def __init__(self):      #instance variable   
    #     self.history = []

    def add_message(self, message):
        self.history.append(message)
    
assistant1 = AIAssistant()
assistant1.add_message("Hola")

print(assistant1.history)


assistant2 = AIAssistant()
assistant2.add_message("Hi")

print(assistant2.history)

print(assistant1.history)