from fastapi import APIRouter, HTTPException
from app.models.request import ChatRequest
from app.services.chat_service import get_chat_response
from app.utils.logger import log

router = APIRouter()

@router.post("/chat")
async def chat_with_pdf(request: ChatRequest):
    try:
        #answers and sources milenge 
        result = await get_chat_response(request.user_id, request.message)
        
        return {
            "user_id": request.user_id,
            "answer": result["answer"],
            "sources": result["sources"] 
        }
    except Exception as e:
        log.error(f"Chat error for user {request.user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Error generating response.")