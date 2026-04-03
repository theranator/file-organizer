# organizer.py

import os
import shutil
import logging
from datetime import datetime
from config import FILE_TYPES

# Always save the log in the project folder regardless of where script is run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "organizer.log")

# Set up logging to write to a file AND show in terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

def get_destination(extension):
    """Return the folder name for a given file extension."""
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Other"

def organize_folder(folder_path):
    """Scan a folder and move files into subfolders by type."""

    if not os.path.exists(folder_path):
        logging.error(f"Folder not found: {folder_path}")
        return

    logging.info(f"Starting organization of: {folder_path}")
    files_moved = 0

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isdir(file_path):
            continue

        extension = os.path.splitext(filename)[1]
        destination_folder = get_destination(extension)
        destination_path = os.path.join(folder_path, destination_folder)
        os.makedirs(destination_path, exist_ok=True)
        destination_file = os.path.join(destination_path, filename)

        shutil.move(file_path, destination_file)
        logging.info(f"Moved: {filename} → {destination_folder}/")
        files_moved += 1

    logging.info(f"Done. {files_moved} file(s) moved.")

if __name__ == "__main__":
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    organize_folder(downloads)
