from rag.embedder import OpenaiEmbedder
from rag.vector_store import FaissVectorStore
from rag.retriever import ResumeRetriever


FAISS_INDEX_PATH = "data/faiss.index"
CHUNKS_METADATA_PATH = "data/chunks_metadata.json"


def main():
  
    dim = 1536

    store = FaissVectorStore(dim=dim)
    store.load(FAISS_INDEX_PATH, CHUNKS_METADATA_PATH)

    print(f"Index loaded. Total vectors: {store.index.ntotal}")

    embedder = OpenaiEmbedder(model="text-embedding-3-small")
    retriever = ResumeRetriever(embedder, store)

    query = input("\nAsk a resume question: ")

    results = retriever.retrieve(query, top_k=5)

    print("\n🔎 Top Results:\n")
    for i, r in enumerate(results, start=1):
        print(f"#{i}")
        print(f"Score: {r['score']:.4f}")
        print(f"Source: {r['source']}")
        print(f"Page: {r.get('page')}")
        print(f"File: {r.get('file')}")
        print(f"Chunk ID: {r.get('chunk_id')}")
        print("Text Preview:")
        print(r["text"][:400])
        print("-" * 60)


if __name__ == "__main__":
    main()
