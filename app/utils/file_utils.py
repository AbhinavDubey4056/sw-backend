import os
from app.config import settings

def get_user_storage_path(user_id: str, subfolder: str):
    """
    Generates paths using centralized config
    Examples: 
    - get_user_storage_path("user_123", "pdfs") -> BASE_DIR/storage/users/user_123/pdfs
    """
    return settings.get_user_storage_path(user_id, subfolder)

def validate_is_pdf(filename: str):
    return filename.lower().endswith('.pdf')