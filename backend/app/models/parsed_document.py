from pydantic import BaseModel, Field
from typing import Any


class ParsedDocument(BaseModel):

    text: str = ""

    page_count: int = 0

    parser: str = ""

    metadata: dict = Field(default_factory=dict)