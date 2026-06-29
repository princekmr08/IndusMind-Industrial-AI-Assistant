from pydantic import BaseModel, Field


class Chunk(BaseModel):

    id: str

    chunk_no: int

    content: str

    metadata: dict = Field(default_factory=dict)

    embedding: list[float] | None = None