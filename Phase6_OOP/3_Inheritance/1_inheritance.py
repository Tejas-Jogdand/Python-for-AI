class AIAgent:

    def __init__(self, name):
        self.name = name

    def respond(self):
        return "General AI response"


class ResearchAgent(AIAgent):              #extends the parent class AIagent

    def research(self):
        return "Researching information"


researcher = ResearchAgent("Research AI")

print(researcher.name)
print(researcher.respond())                #child class instance can access parent class methods/variables
print(researcher.research())            