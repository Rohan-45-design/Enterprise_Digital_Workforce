from agents.base_agent import BaseAgent

from tools.retriever import (
    retrieve_documents
)

from tools.project_analyzer import (
    analyze_project
)


class KnowledgeADKAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="KnowledgeAgent",
            skills=[
                "knowledge_retrieval",
                "documentation_search",
                "project_health_analysis",
                "bottleneck_detection"
            ]
        )

    def process_message(self, message):

        print(
            "\n[Knowledge Agent] Message Received"
        )

        query = (
            message.payload["query"]
            .lower()
        )

        if (
            "project" in query
            or "health" in query
            or "bottleneck" in query
            or "status" in query
        ):

            report = analyze_project()

            return {

                "agent":
                    self.get_name(),

                "task":
                    "Project Health Analysis",

                "project_report":
                    report,

                "root_cause_documents":
                    report[
                        "documentation_evidence"
                    ]
            }

        results = retrieve_documents(
            query
        )

        return {

            "agent":
                self.get_name(),

            "task":
                message.task,

            "results":
                results
        }