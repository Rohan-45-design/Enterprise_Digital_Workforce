from agents.base_agent import BaseAgent

from tools.gemini_client import generate_response

from tools.critical_path import (
    analyze_critical_path
)

from tools.risk_scoring import (
    calculate_risk_score
)


class WorkflowADKAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="WorkflowAgent",
            skills=[
                "workflow_generation",
                "incident_response",
                "predictive_analysis",
                "critical_path_analysis",
                "risk_scoring"
            ]
        )

    def process_message(self, message):

        print("\n[Workflow Agent] Message Received")

        issue = message.payload.get(
            "issue",
            ""
        )

        knowledge = message.payload.get(
            "knowledge",
            ""
        )

        # -----------------------------
        # Phase 7 Analytics
        # -----------------------------

        critical_path_report = (
            analyze_critical_path()
        )

        risk_report = (
            calculate_risk_score()
        )

        # -----------------------------
        # Gemini Prompt
        # -----------------------------

        prompt = f"""
You are an Enterprise Project Management AI.

Project Issue:
{issue}

Knowledge Analysis:
{knowledge}

Critical Path Analysis:
{critical_path_report}

Risk Analysis:
{risk_report}

Generate:

1. Executive Summary

2. Current Project Health

3. Current Bottleneck

4. Critical Path

5. Risk Assessment

6. Recommended Actions

7. Best Path Forward

8. Completion Probability

9. Estimated Resolution Time

Return a professional enterprise report.
"""

        ai_response = generate_response(
            prompt
        )

        return {

            "agent":
                self.get_name(),

            "task":
                message.task,

            "critical_path":
                critical_path_report,

            "risk_analysis":
                risk_report,

            "response":
                ai_response
        }