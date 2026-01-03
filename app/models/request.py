from pydantic import BaseModel

class ChatRequest(BaseModel):
    user_id: str
    message: str

class UploadResponse(BaseModel):
    status: str
    message: str
    user_id: str
    file_name: str