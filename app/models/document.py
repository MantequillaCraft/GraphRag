import datetime
import uuid

from typing import Literal, Optional
from pydantic import BaseModel, Field


class Document(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    kb_id: str
    name: str
    source_type: str
    # source: str
    size_bytes: Optional[int] = None
    status: Literal["pending", "processing", "completed", "failed"]
    created_at: str = Field(default_factory=lambda: str(datetime.datetime.now()))
    processed_at: Optional[str] = None


class DocumentCreate(BaseModel):
    name: str
    source_type: Literal["pdf", "txt", "markdown", "url"]
    source: str
    size_bytes: Optional[int] = None
