import json
from ingestion.pdf_loader import extract_text_from_pdf
from ingestion.text_loader import load_text,load_markdown_folder
from utils.central_logging import setup_logging,get_logger


setup_logging()
logger = get_logger("loader")

def ingest_data(resume_pdf_path:str,linked_path:str,github_folder_path:str) -> list[dict]:

    dataset = []

    pdf_pages =  extract_text_from_pdf(resume_pdf_path,"resume.pdf")
    dataset.append(pdf_pages)
    linked_resume = extract_text_from_pdf(linked_path,"linked_page.pdf")
    dataset.append(linked_resume)

    github_docs = load_markdown_folder(github_folder_path,"github_readmes")
    dataset.append(github_docs)

    return dataset


if __name__ == "__main__":
    
     dataset = ingest_data("./data/resume.pdf","./data/profile.pdf","./data")

     with open("./data/dataset.json","w",encoding="utf-8") as file:
        json.dump(dataset,file,indent=2,ensure_ascii=False)

     logger.info(f"Ingestion completed. Total document loaded: {len(dataset)}")
     logger.info("Saved to: data/dataset.json")    