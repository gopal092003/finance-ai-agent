# app/api/v1/endpoints/upload.py

import os
import uuid
from fastapi import APIRouter, UploadFile, File

from app.config import get_settings

router = APIRouter()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    settings = get_settings()

    file_id = str(uuid.uuid4())
    file_ext = file.filename.split(".")[-1]

    save_path = os.path.join(settings.RAW_DATA_PATH, f"{file_id}.{file_ext}")
    os.makedirs(settings.RAW_DATA_PATH, exist_ok=True)

    with open(save_path, "wb") as f:
        content = await file.read()
        f.write(content)

    return {
        "success": True,
        "file_id": file_id,
        "filename": file.filename,
    }