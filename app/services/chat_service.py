from app.core.index_manager import IndexManager
from app.utils.logger import log

async def get_chat_response(user_id: str, query: str):
    log.info(f"Processing query for user {user_id}: {query}")
    
    manager = IndexManager(user_id)
    index = manager.load_index()
    
    # Create the query engine using the local Mistral LLM [cite: 15, 29]
    query_engine = index.as_query_engine(llm=manager.llm)
    
    # Generate answer based on PDF context [cite: 30]
    response = query_engine.query(query)
    
    return {
        "answer": str(response),
        "sources": [n.node.get_content()[:200] for n in response.source_nodes]
    }