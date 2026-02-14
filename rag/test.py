import json
from rag.embedder import OpenaiEmbedder
from rag.vector_store import FaissVectorStore
from rag.retriever import ResumeRetriever


with open("./data/dataset.json","r",encoding="utf-8") as file:
    dataset = json.load(file)

metadatas = []
texts = []

for docs in dataset:
    for doc in docs:
        texts.append(doc["text"])
        metadatas.append(doc)
    

embedder = OpenaiEmbedder()
embeddings = embedder.embed_multiple_texts(texts)


dim = len(embeddings[0])
store = FaissVectorStore(dim=dim)

store.add_embedding(embeddings, metadatas)


store.save_data("./data/faiss.index", "./data/metadata.json")

store2 = FaissVectorStore(dim=dim)
store2.load("data/faiss.index", "data/metadata.json")

retriever = ResumeRetriever(embedder, store2)

query = "What is knowbot?"
results = retriever.retrieve(query, top_k=5)


print("\nTop Results:\n")
for r in results:
    print("Score:", r["score"])
    print("Source:", r["source"])
    print("Preview:", r["text"][:200])
    print("-" * 50)
