from pydantic import BaseModel, Field
from typing import Any


class DocumentInfo(BaseModel):

    id: str

    filename: str

    stored_filename: str

    extension: str

    path: str

    status: str

    uploaded_at: Any