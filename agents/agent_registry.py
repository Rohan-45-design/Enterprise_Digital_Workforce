class AgentRegistry:

    def __init__(self):

        self.agents = {}

    def register_agent(self, agent):

        self.agents[
            agent.get_name()
        ] = agent

    def get_agent(self, name):

        return self.agents.get(name)

    def get_all_agents(self):

        return list(
            self.agents.values()
        )

    def list_agents(self):

        return list(
            self.agents.keys()
        )