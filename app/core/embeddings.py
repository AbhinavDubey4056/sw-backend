from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from app.config import settings
from app.utils.logger import log

def get_embedding_model():
    log.info(f"Initializing embedding model: {settings.EMBED_MODEL_NAME}")
    
    # This will download the model (once) and run it locally
    return HuggingFaceEmbedding(
        model_name=settings.EMBED_MODEL_NAME,
        # Helps with speed on Mac
        device="cpu" 
    )