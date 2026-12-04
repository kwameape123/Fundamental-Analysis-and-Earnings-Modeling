
import logging
from pathlib import Path

def setup_logging():

    # Get project root directory
    project_root = Path(__file__).resolve().parent.parent.parent

    # Create logs directory if it doesn't exist
    log_directory = project_root / "logs"
    log_directory.mkdir(parents=True, exist_ok=True)

    # Specify log file location
    log_file = log_directory / "project.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, mode="a", encoding="utf-8")
        ]
    )
