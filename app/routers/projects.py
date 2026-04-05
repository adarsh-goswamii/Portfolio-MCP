from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.project import Document, Project
from app.schemas.project import UpsertDocument, UpsertProject

router = APIRouter(prefix="/tools/projects", tags=["projects"])


@router.post("/upsert")
def upsert_project(payload: UpsertProject, db: Session = Depends(get_db)):
    if payload.id:
        row = db.get(Project, payload.id)
        if row:
            for k, v in payload.model_dump(exclude={"id"}).items():
                setattr(row, k, v)
            db.commit()
            db.refresh(row)
            return {"status": "updated", "id": str(row.id)}

    row = Project(**payload.model_dump(exclude={"id"}))
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "created", "id": str(row.id)}


@router.post("/documents/upsert")
def upsert_document(payload: UpsertDocument, db: Session = Depends(get_db)):
    if payload.id:
        row = db.get(Document, payload.id)
        if row:
            for k, v in payload.model_dump(exclude={"id"}).items():
                setattr(row, k, v)
            db.commit()
            db.refresh(row)
            return {"status": "updated", "id": str(row.id)}

    row = Document(**payload.model_dump(exclude={"id"}))
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "created", "id": str(row.id)}


@router.post("/documents/delete")
def delete_document(id: UUID, db: Session = Depends(get_db)):
    row = db.get(Document, id)
    if not row:
        return {"status": "not_found"}
    db.delete(row)
    db.commit()
    return {"status": "deleted", "id": str(id)}
