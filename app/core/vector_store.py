import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore
from app.config import settings

def get_vector_store(user_id: str):
    # Path where this specific user's database is stored
    user_db_path = f"{settings.STORAGE_DIR}/{user_id}/chroma_db"
    
    # Initialize the persistent Chroma client
    db = chromadb.PersistentClient(path=user_db_path)
    
    # Create or load a collection for the user
    chroma_collection = db.get_or_create_collection(f"collection_{user_id}")
    
    return ChromaVectorStore(chroma_collection=chroma_collection)