from  pypdf import PdfReader


def extract_text_from_pdf(pdf_path:str,source:str) -> list[dict]:

    reader = PdfReader(pdf_path)
    pages_data = []

    for i,page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages_data.append(
            {
                "page": i+1,
                "text": text.strip(),
                "source": source
            }
        )

    return pages_data




def pdf_to_text(pdf_path:str,source:str) -> str:

    pages = extract_text_from_pdf(pdf_path,source)
    full_text = "\n\n".join([f"---Page {p["page"]}--- {p["source"]} \n --- \n {p["text"]}" for p in pages])
    return full_text