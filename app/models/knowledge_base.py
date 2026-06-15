from typing import Optional
import uuid
import datetime
from pydantic import BaseModel, Field


class KnowledgeBase(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    created_at: str = Field(default_factory=lambda: str(datetime.datetime.now()))
    updated_at: Optional[str]


class KnoweledgeBaseCreate(BaseModel):
    name: str
    description: str
