from pydantic import BaseModel


class CreateSession(BaseModel):
    title: str


class ChatMessage(BaseModel):
    session_id: str
    role: str
    content: str