from uuid import UUID

from pydantic import BaseModel


class UpsertSkill(BaseModel):
    id: UUID | None = None
    name: str
    category: str
    sort_order: int = 0
