from fastapi import APIRouter
import shutil
import os
from app.config import settings

router = APIRouter()

@router.delete("/session/{user_id}")
async def clear_session(user_id: str):
    """Deletes all user data (PDFs and Index) to reset state."""
    user_path = f"{settings.STORAGE_DIR}/{user_id}"
    if os.path.exists(user_path):
        shutil.rmtree(user_path)
        return {"status": "success", "message": f"Session cleared for {user_id}"}
    return {"status": "error", "message": "User not found"}