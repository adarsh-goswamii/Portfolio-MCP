from typing import Any
from uuid import UUID

from pydantic import BaseModel


class UpsertProject(BaseModel):
    id: UUID | None = None
    slug: str
    name: str
    short_description: str
    icon_url: str | None = None
    github_url: str | None = None
    live_url: str | None = None
    tags: list[str] = []
    sort_order: int = 0


class UpsertDocument(BaseModel):
    id: UUID | None = None
    project_id: UUID
    type: str
    title: str
    content: Any = []
    status: str = "draft"
    sort_order: int = 0
