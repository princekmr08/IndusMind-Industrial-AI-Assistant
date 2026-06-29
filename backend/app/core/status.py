from enum import Enum


class DocumentStatus(str, Enum):

    UPLOADED = "UPLOADED"

    PARSING = "PARSING"

    OCR = "OCR"

    CHUNKING = "CHUNKING"

    EMBEDDING = "EMBEDDING"

    GRAPH = "GRAPH"

    READY = "READY"

    FAILED = "FAILED"