from utils.central_logging import get_logger
import json
import os
import faiss
import numpy as np


logger = get_logger("vectore_store")

def normalize_vectors(vectors: np.ndarray) -> np.ndarray:
    faiss.normalize_L2(vectors)
    return vectors

class FaissVectorStore:

    def __init__(self,dim:int):
        self.dim = dim
        self.index = faiss.IndexFlatIP(dim)
        self.metadata = []
    

    def add_embedding(self, embeddings: list[list[float]], metadatas: list[dict]):

        if len(embeddings) == 0:
            message = "Embedding list is empty"
            logger.error(message)
            raise ValueError(message)

        if len(embeddings) != len(metadatas):
            message = "Embeddings and metadata must have same length."
            logger.error(message)
            raise ValueError(message)
        
        
        vectors = np.array(embeddings,dtype="float32")
        vectors = normalize_vectors(vectors)
        self.index.add(vectors)
        self.metadata.extend(metadatas)
    

    def search(self, query_embedding: list[float], top_k: int = 5):

        results = []

        if self.index.ntotal == 0:
            return []
        
        query_vec = np.array([query_embedding],dtype="float32")
        distances, indices = self.index.search(query_vec, top_k)

        
        for dist, idx in zip(distances[0], indices[0]):
            if idx == -1:
                continue

            results.append({
                "score": float(dist),
                "metadata": self.metadata[idx]
            })

        return results
    

    def save_data(self, index_path: str, metadata_path: str):

        faiss.write_index(self.index,index_path)

        with open(metadata_path,"w",encoding="utf-8") as file:
            json.dump(self.metadata,file,indent=2,ensure_ascii=False)
        
    
    def load(self, index_path: str, metadata_path: str):

        if not os.path.exists(index_path):
            message = f"FAISS index file not found: {index_path}"
            logger.error(message)
            raise FileNotFoundError(message)

        if not os.path.exists(metadata_path):
            message = f"Metadata file not found: {metadata_path}"
            logger.error(message)
            raise FileNotFoundError(message)

        self.index = faiss.read_index(index_path)

        with open(metadata_path,'r',encoding="utf-8") as file:
            self.metadata = json.load(file)

            
