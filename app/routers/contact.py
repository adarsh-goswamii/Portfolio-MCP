from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.contact import ContactSubmission
from app.schemas.contact import LogContactSubmission

router = APIRouter(prefix="/tools/contact", tags=["contact"])


@router.post("/log")
def log_contact_submission(payload: LogContactSubmission, db: Session = Depends(get_db)):
    row = ContactSubmission(**payload.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "logged", "id": str(row.id)}
