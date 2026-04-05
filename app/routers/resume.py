import base64

import boto3
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.models.resume import ResumeVersion
from app.schemas.resume import PromoteResume, UploadResume

router = APIRouter(prefix="/tools/resume", tags=["resume"])


@router.post("/upload")
def upload_resume(payload: UploadResume, db: Session = Depends(get_db)):
    file_bytes = base64.b64decode(payload.file_base64)
    s3_key = f"resumes/{payload.version_label}/{payload.filename}"

    s3 = boto3.client("s3", region_name=settings.AWS_REGION)
    s3.put_object(
        Bucket=settings.S3_BUCKET,
        Key=s3_key,
        Body=file_bytes,
        ContentType="application/pdf",
    )

    row = ResumeVersion(s3_key=s3_key, version_label=payload.version_label, is_active=False)
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"status": "uploaded", "id": str(row.id), "s3_key": s3_key}


@router.post("/promote")
def promote_resume(payload: PromoteResume, db: Session = Depends(get_db)):
    # Deactivate all versions
    db.query(ResumeVersion).update({ResumeVersion.is_active: False})

    row = db.get(ResumeVersion, payload.id)
    if not row:
        return {"status": "not_found"}

    row.is_active = True
    db.commit()
    return {"status": "promoted", "id": str(row.id), "version_label": row.version_label}
