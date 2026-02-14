
from ntpath import isdir
from utils.central_logging import get_logger
from huggingface_hub import snapshot_download
from huggingface_hub import login
from dotenv import load_dotenv
import os

logger = get_logger("download")

load_dotenv(override=True)

hf_token = os.getenv("HF_TOKEN")
path = "data"


if hf_token:
    logger.info("Hugging face token has been set")
else:
    logger.info("Error no hugging face token found")

try:
    login(hf_token)
    logger.info("Logging to Hugging face has been successful")
except Exception as e:
    logger.exception(f"An error occurred when loging to Hugging face: {e}")


def download_assets():
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        repo_id = "Cedric07/data"
        local_download_path = snapshot_download(
            repo_id=repo_id,
            repo_type="dataset",
            local_dir = path,
            local_dir_use_symlinks=False,
        )
        logger.info(f"Downloaded to: {local_download_path}")


download_assets()