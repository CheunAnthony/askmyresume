from utils.central_logging import setup_logging
from download import download_assets
from ui.gradio_app import launch_ui




setup_logging()
download_assets()

if __name__ == "__main__":
    launch_ui()