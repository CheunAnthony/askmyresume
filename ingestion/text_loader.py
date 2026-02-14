import os
import glob
from unittest import result

def load_text(file_path:str) -> str:
    text = ""
    if not os.path.exists(file_path):
        return ""
    
    with open(file_path,"r",encoding="utf-8") as file:
        text = file.read().strip()
    
    return text


def load_markdown_folder(folder_path:str,source:str) -> list[dict]:
    results = []
    md_files = glob.glob(os.path.join(folder_path,"*.md"))
    
    for md_file in md_files:
        text = load_text(md_file)
        results.append({
            "source":source,
            "file":os.path.basename(md_file),
            "text":text
        })
    
    return results