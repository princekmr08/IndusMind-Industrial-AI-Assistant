from pydantic import BaseModel


class Chunk(BaseModel):

    chunk_no: int

    content: str

    metadata: dict