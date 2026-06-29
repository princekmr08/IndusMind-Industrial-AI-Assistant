from pydantic import BaseModel, Field


class SearchResult(BaseModel):

    chunk_id: str

    score: float

    content: str

    metadata: dict = Field(default_factory=dict)