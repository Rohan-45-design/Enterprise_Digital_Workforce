class AgentPlanner:

    def select_agents(
        self,
        query,
        registry
    ):

        query = query.lower()

        selected_agents = []

        # Project analysis

        if (
            "project" in query
            or "health" in query
            or "bottleneck" in query
            or "status" in query
        ):

            for agent in registry.get_all_agents():

                if (
                    "project_health_analysis"
                    in agent.get_skills()
                ):

                    selected_agents.append(
                        agent
                    )

            return selected_agents

        for agent in registry.get_all_agents():

            if (
                "knowledge_retrieval"
                in agent.get_skills()
            ):

                selected_agents.append(
                    agent
                )

            elif (
                "workflow_generation"
                in agent.get_skills()
            ):

                selected_agents.append(
                    agent
                )

        return selected_agents