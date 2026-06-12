from fastapi import FastAPI
from pydantic import BaseModel

from adk_agents.supervisor_adk_agent import SupervisorADKAgent

app = FastAPI(
    title="Enterprise Digital Workforce Platform",
    version="1.0"
)


class QueryRequest(BaseModel):
    query: str


supervisor = SupervisorADKAgent()


@app.get("/")
def home():

    return {
        "message": "Enterprise Digital Workforce Platform API Running"
    }


@app.post("/query")
def process_query(request: QueryRequest):

    print("\n")
    print("[API] Received Enterprise Query")
    print("\n")

    response = supervisor.run(request.query)

    return {
        "status": "success",
        "response": response
    }