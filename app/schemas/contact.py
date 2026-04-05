from pydantic import BaseModel


class LogContactSubmission(BaseModel):
    name: str
    email: str
    message: str
