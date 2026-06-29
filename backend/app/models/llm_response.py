from pydantic import BaseModel


class LLMResponse(BaseModel):

    answer: str

    sources: list[str]

    confidence: float