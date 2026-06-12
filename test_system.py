from adk_agents.supervisor_adk_agent import (
    SupervisorADKAgent
)

print("STARTING TEST")

supervisor = SupervisorADKAgent()

response = supervisor.run(
    "Analyze project bottleneck"
)

print("\nRESULT:\n")

print(response)