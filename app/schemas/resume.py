from uuid import UUID

from pydantic import BaseModel


class UploadResume(BaseModel):
    version_label: str
    file_base64: str
    filename: str


class PromoteResume(BaseModel):
    id: UUID
