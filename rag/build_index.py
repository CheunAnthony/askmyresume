import os
import json
from rag.embedder import OpenaiEmbedder
from rag.vector_store import FaissVectorStore
from rag.chunker import chunk_document
from utils.central_logging import setup_logging,get_logger



setup_logging()
logger  = get_logger("index_building")

DATASET_PATH = "./data/dataset.json"
FAISS_INDEX_PATH = "./data/faiss.index"
CHUNKS_METADATA_PATH = "./data/chunks_metadata.json"


def build_index(chunk_size:int=800,chunk_overlap=150):

    if not os.path.exists(DATASET_PATH):
        message = f"Missing dataset file: {DATASET_PATH}"
        logger.error(message)
        raise FileNotFoundError(message)
    
    with open(DATASET_PATH,"r",encoding="utf-8") as file:
        dataset = json.load(file)
    
    chunks = chunk_document(dataset,chunk_size=chunk_size,chunk_overlap=chunk_overlap)

    if not chunks:
        message = "No chunks were created. Check dataset content."
        logger.error(message)
        raise ValueError(message)
    
    texts = [chunk["text"] for chunk in chunks]

    embedder = OpenaiEmbedder(model="text-embedding-3-small")
    embedding = embedder.embed_multiple_texts(texts)


    dim = len(embedding[0])

    store = FaissVectorStore(dim)
    store.add_embedding(embedding,chunks)

    store.save_data(FAISS_INDEX_PATH,CHUNKS_METADATA_PATH)

    logger.info("Saving FAISS index + chunk metadata...")


if __name__ == "__main__":
    build_index(chunk_size=800,chunk_overlap=150)