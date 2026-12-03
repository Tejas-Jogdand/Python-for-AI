# Create a Calculator class with an add() method.

# Then create another class called AIAssistant that uses 
# the Calculator class through composition.

# This will test whether you've understood the difference 
# between inheritance and composition.


class Calculator:

    def add(self,a,b) -> int:
        return a+b

class AIAssistant:

    def __init__(self):
        self.calculator = Calculator()

    def calculate(self, a, b):
        return self.calculator.add(a,b)

obj = AIAssistant()
print(obj.calculate(2,3))