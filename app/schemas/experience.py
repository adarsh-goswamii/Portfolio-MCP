from uuid import UUID

from pydantic import BaseModel


class UpsertExperience(BaseModel):
    id: UUID | None = None
    role: str
    company: str
    description: str
    tech_tags: list[str] = []
    start_year: int
    end_year: int | None = None
    sort_order: int = 0


class DeleteById(BaseModel):
    id: UUID
