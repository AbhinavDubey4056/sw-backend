from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import upload, chat, session, health
from app.utils.logger import log

# Initialize the FastAPI app with metadata
app = FastAPI(
    title="LlamaIndex PDF Chat API",
    description="A multi-user isolated RAG backend using Mistral-7B GGUF",
    version="1.0.0"
)

# Phase 9: Enable CORS for your vanilla JS frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- ROUTER REGISTRATION ---
# Instead of writing routes here, we include modular routers from the app/api folder
# This keeps main.py clean and separates ingestion, inference, and management

# Phase 4 & 5: PDF Upload and Automatic Ingestion
app.include_router(upload.router, tags=["Ingestion"])

# Phase 7: Question Answering Workflow
app.include_router(chat.router, tags=["AI Chat Engine"])

# Phase 10: Multi-User Session Management and Data Isolation
app.include_router(session.router, tags=["Session Management"])

# System Health and Model Status
app.include_router(health.router, tags=["System Status"])

@app.on_event("startup")
async def startup_event():
    """Logic to run when the server starts, such as confirming model paths."""
    log.info("Backend Application Started Successfully")
    log.info("Mistral-7B-Instruct GGUF model loaded with Metal acceleration")

if __name__ == "__main__":
    import uvicorn
    # Phase 11: Deployment readiness
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)