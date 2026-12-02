class Calculator:

    def add(self, a, b):
        return a + b


class WebSearch:

    def search(self, query):
        return f"Searching for: {query}"


class AIAssistant:

    def __init__(self):
        self.calculator = Calculator()
        self.web_search = WebSearch()

    def calculate(self, a, b):
        return self.calculator.add(a, b)

    def search(self, query):
        return self.web_search.search(query)


assistant = AIAssistant()

print(assistant.calculate(10, 20))
print(assistant.search("Agentic AI"))