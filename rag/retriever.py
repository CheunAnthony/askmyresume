from rag.embedder import OpenaiEmbedder
from rag.vector_store import FaissVectorStore
from typing import List, Dict, Any, Optional

class ResumeRetriever:

    DIM = 1536
    FAISS_INDEX_PATH = "./data/faiss.index"
    CHUNKS_METADATA_PATH = "./data/chunks_metadata.json"
    EMBEDDING_MODEL = "text-embedding-3-small"

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ResumeRetriever, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self,embedder:Optional[OpenaiEmbedder] = None,vector_store:Optional[FaissVectorStore]=None):

        if self._initialized:
            return

        if embedder is None:
            embedder = OpenaiEmbedder(model=self.EMBEDDING_MODEL)
        
        if vector_store is None:
            vector_store = FaissVectorStore(dim=self.DIM)
            vector_store.load(self.FAISS_INDEX_PATH,self.CHUNKS_METADATA_PATH)
        
        self.embedder = embedder
        self.vector_store = vector_store
        self._initialized = True
    
    def retrieve(self, query: str, top_k: int = 5) -> list[dict]:

        formatted = []

        if not query or not query.strip():
            return []
        
        query_embedding = self.embedder.embed_text(query)
        results = self.vector_store.search(query_embedding, top_k=top_k)

        for r in results:
            meta = r["metadata"]
            formatted.append({
                "score": r["score"],
                "source": meta.get("source", "unknown"),
                "text": meta.get("text", ""),
                "page":meta.get("page",""),
                "file":meta.get("file",""),
                "chunk_id":meta.get("chunk_id",""),
                "metadata": meta
            })
        
        return formatted
    
