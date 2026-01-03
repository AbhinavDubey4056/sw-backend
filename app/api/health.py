from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "engine": "LlamaIndex + Mistral-7B-GGUF",
        "device": "Mac Metal GPU"
    }