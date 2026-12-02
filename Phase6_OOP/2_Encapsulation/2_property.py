#Property decorator

class AIAssistant:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")

        self._name = value

obj = AIAssistant("Tejas")

print(obj.name)          #calls getter
obj.name = "ChatGpt"     #calls setter
print(obj.name)          