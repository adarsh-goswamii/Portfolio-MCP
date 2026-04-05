from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.social_link import SocialLink
from app.schemas.social_link import UpsertSocialLink

router = APIRouter(prefix="/tools/social-links", tags=["social-links"])


@router.post("/upsert")
def upsert_social_link(payload: UpsertSocialLink, db: Session = Depends(get_db)):
    if payload.id:
        row = db.get(SocialLink, payload.id)
        if row:
            for k, v in payload.model_dump(exclude={"id"}).items():
                setattr(row, k, v)
            db.commit()
            db.refresh(row)
            return {"status": "updated", "id": str(row.id)}

    row = SocialLink(**payload.model_dump(exclude={"id"}))
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "created", "id": str(row.id)}
