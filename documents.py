import os
from fastapi import APIRouter, UploadFile, File
from app.core.config import UPLOAD_DIR
from app.services.document_service import process_document

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    process_document(file_path)

    return {"status": "success", "filename": file.filename}
