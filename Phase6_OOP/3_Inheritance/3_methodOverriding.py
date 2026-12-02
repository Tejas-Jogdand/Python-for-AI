class AIAgent:

    def respond(self):
        # print("asfasf")   #test with super()           
        return "General response"


class ResearchAgent(AIAgent):

    def respond(self):
        # super().respond()     #super can not prevent overriding but can preserve the parent class logic 
        return "Research-based response"


agent = ResearchAgent()

print(agent.respond())