import datetime
from pydantic import BaseModel, Field


class EpisodeDraft(BaseModel):
    name: str
    episode_body: str
    episode_type: str = "text"
    source: str = "document_upload"
    # source_description: str
    reference_time: datetime.datetime = Field(
        default_factory=lambda: datetime.datetime.now()
    )
    # group_id: str
    metadata: dict[str, str | int | float | bool | None]
