from pydantic import BaseModel, Field

from app.models.document import DocumentInfo
from app.models.parsed_document import ParsedDocument
from app.models.chunk import Chunk
from app.models.search_result import SearchResult


class DocumentProcessor(BaseModel):

    document: DocumentInfo

    parsed: ParsedDocument = Field(
        default_factory=ParsedDocument
    )

    chunks: list[Chunk] = Field(
        default_factory=list
    )

    search_results: list[SearchResult] = Field(
        default_factory=list
    )