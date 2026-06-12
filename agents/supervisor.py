from agents.knowledge_agent import knowledge_agent
from agents.workflow_agent import workflow_agent


def supervisor_agent(query):

    print("[Supervisor] Received issue.")

    print("[Supervisor] Delegating to Knowledge Agent.")

    knowledge_results = knowledge_agent(query)

    print("[Supervisor] Delegating to Workflow Agent.")

    workflow_results = workflow_agent(
        query,
        knowledge_results
    )

    final_response = {
        "query": query,
        "knowledge_results": knowledge_results,
        "workflow_response": workflow_results
    }

    return final_response