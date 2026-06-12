from adk_agents.knowledge_adk_agent import KnowledgeADKAgent
from adk_agents.workflow_adk_agent import WorkflowADKAgent

from a2a.message import AgentMessage
from a2a.router import A2ARouter

from agents.agent_registry import AgentRegistry
from agents.agent_planner import AgentPlanner


class SupervisorADKAgent:

    def __init__(self):

        self.router = A2ARouter()

        self.registry = AgentRegistry()

        self.planner = AgentPlanner()

        # Register agents

        self.registry.register_agent(
            KnowledgeADKAgent()
        )

        self.registry.register_agent(
            WorkflowADKAgent()
        )

    def run(self, query):

        print("\n")
        print("[Supervisor Agent] Received Issue")

        selected_agents = self.planner.select_agents(
            query,
            self.registry
        )

        results = []

        knowledge_results = None

        for agent in selected_agents:

            # Knowledge Agent

            if (
                "knowledge_retrieval"
                in agent.get_skills()
            ):

                message = AgentMessage(
                    sender="SupervisorAgent",
                    receiver=agent.get_name(),
                    task="Retrieve Enterprise Knowledge",
                    payload={
                        "query": query
                    }
                )

                routed_message = self.router.send_message(
                    message
                )

                knowledge_results = (
                    agent.process_message(
                        routed_message
                    )
                )

                results.append(
                    knowledge_results
                )

            # Workflow Agent

            elif (
                "workflow_generation"
                in agent.get_skills()
            ):

                message = AgentMessage(
                    sender="SupervisorAgent",
                    receiver=agent.get_name(),
                    task="Generate Workflow Response",
                    payload={
                        "issue": query,
                        "knowledge": knowledge_results
                    }
                )

                routed_message = self.router.send_message(
                    message
                )

                workflow_results = (
                    agent.process_message(
                        routed_message
                    )
                )

                results.append(
                    workflow_results
                )

        return {
            "query": query,
            "results": results
        }