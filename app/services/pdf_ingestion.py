import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from app.core.index_manager import IndexManager
from app.utils.logger import log

async def ingest_pdf(user_id: str, file_path: str):
    log.info(f"Starting ingestion for user: {user_id}, file: {file_path}")
    
    manager = IndexManager(user_id)
    
    # LlamaIndex handles extraction and chunking automatically [cite: 4, 23]
    reader = SimpleDirectoryReader(input_files=[file_path])
    documents = reader.load_data()
    
    # Convert chunks to embeddings and store in ChromaDB [cite: 25, 26]
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=manager.storage_context,
        embed_model=manager.embed_model,
        show_progress=True
    )
    
    log.info(f"Successfully indexed PDF for user: {user_id}")
    return index