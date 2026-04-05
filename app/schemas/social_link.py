from uuid import UUID

from pydantic import BaseModel


class UpsertSocialLink(BaseModel):
    id: UUID | None = None
    platform: str
    url: str
    label: str
