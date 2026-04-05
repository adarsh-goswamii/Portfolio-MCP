from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.experience import Experience
from app.schemas.experience import UpsertExperience

router = APIRouter(prefix="/tools/experience", tags=["experience"])


@router.post("/upsert")
def upsert_experience(payload: UpsertExperience, db: Session = Depends(get_db)):
    if payload.id:
        row = db.get(Experience, payload.id)
        if row:
            for k, v in payload.model_dump(exclude={"id"}).items():
                setattr(row, k, v)
            db.commit()
            db.refresh(row)
            return {"status": "updated", "id": str(row.id)}

    row = Experience(**payload.model_dump(exclude={"id"}))
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "created", "id": str(row.id)}


@router.post("/delete")
def delete_experience(id: UUID, db: Session = Depends(get_db)):
    row = db.get(Experience, id)
    if not row:
        return {"status": "not_found"}
    db.delete(row)
    db.commit()
    return {"status": "deleted", "id": str(id)}
