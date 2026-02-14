import hashlib
from typing import List, Dict
from langchain_text_splitters import RecursiveCharacterTextSplitter



def generate_chink_id(text: str, prefix: str = "chunk") -> str:

    h = hashlib.md5(text.encode("utf-8")).hexdigest()[:12]
    return f"{prefix}_{h}"


def chunk_document( dataset: List[Dict],chunk_size: int = 800,chunk_overlap: int = 150) -> List[Dict]:

    all_chunks = []
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    for docs in dataset:
        for doc in docs:
            raw_text = doc.get("text","")

            if not raw_text or  not raw_text.strip():
                continue

            chunks = splitter.split_text(raw_text)

            for i,chunk in enumerate(chunks):
                chunk = chunk.strip()
                if not chunk:
                    continue

                prefix = f"{doc.get('source','unknown')}"

                if doc.get("page") is not None:
                    prefix += f"_page{doc['page']}"
                
                if doc.get("file") is not None:
                    prefix += f"_{doc['file']}"
                
                chunk_id = generate_chink_id(raw_text,prefix)
                
                all_chunks.append({
                    "chunk_id":chunk_id,
                    "text":raw_text,
                    "source":doc.get("source"),
                    "page":doc.get("page"),
                    "file":doc.get("file")
                })

    return all_chunks

