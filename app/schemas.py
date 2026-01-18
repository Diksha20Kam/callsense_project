from pydantic import BaseModel
class CallCreate(BaseModel):
    caller: str
    agent: str
