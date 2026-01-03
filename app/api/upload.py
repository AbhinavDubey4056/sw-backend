from fastapi import APIRouter, UploadFile, File, Form, HTTPException
import os
import shutil
from app.services.pdf_ingestion import ingest_pdf
from app.utils.logger import log
from app.config import settings

router = APIRouter()

@router.post("/upload")
async def upload_pdf(
    user_id: str = Form(...), 
    file: UploadFile = File(...)
):
    # Standard PDF validation
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    # Use the centralized path method from config
    user_pdf_dir = settings.get_user_storage_path(user_id, "pdfs")
    
    file_path = os.path.join(user_pdf_dir, file.filename)
    
    try:
        # Save file to disk
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Trigger LlamaIndex automatic ingestion
        await ingest_pdf(user_id, file_path)
        
        return {
            "status": "success", 
            "message": f"File {file.filename} indexed for user {user_id}",
            "user_id": user_id
        }
    except Exception as e:
        log.error(f"Upload error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal processing error.")