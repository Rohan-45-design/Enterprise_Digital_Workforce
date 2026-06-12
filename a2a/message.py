from pydantic import BaseModel


class AgentMessage(BaseModel):

    sender: str

    receiver: str

    task: str

    payload: dict