from pydantic import BaseModel
from typing import List, Optional

class SourceNode(BaseModel):
    text_snippet: str
    page_label: Optional[str] = None

class ChatResponse(BaseModel):
    user_id: str
    answer: str
    sources: List[SourceNode]

class UploadResponse(BaseModel):
    status: str
    message: str
    file_name: str