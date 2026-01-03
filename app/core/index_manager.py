from llama_index.core import StorageContext, VectorStoreIndex
from app.core.llm import get_llm
from app.core.embeddings import get_embedding_model
from app.core.vector_store import get_vector_store

class IndexManager:
    def __init__(self, user_id: str):
        self.user_id = user_id
        
        # Initialize components
        self.llm = get_llm()
        self.embed_model = get_embedding_model()
        self.vector_store = get_vector_store(user_id)
        
        # Link the vector store to LlamaIndex storage
        self.storage_context = StorageContext.from_defaults(
            vector_store=self.vector_store
        )

    def load_index(self):
        """Loads the existing index for the user"""
        return VectorStoreIndex.from_vector_store(
            self.vector_store,
            embed_model=self.embed_model
        )