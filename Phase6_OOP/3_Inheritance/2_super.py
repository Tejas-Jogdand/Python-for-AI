class AIAgent:

    def __init__(self, name):
        self.name = name


class ResearchAgent(AIAgent):

    def __init__(self, name, research_area):
        super().__init__(name)                   #super().__init__(name) calls the parent class's initializer. 
        self.research_area = research_area


researcher = ResearchAgent("Research AI", "Generative AI")

print(researcher.name)
print(researcher.research_area)