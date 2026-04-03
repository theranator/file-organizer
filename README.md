# File Organizer

A Python automation script that sorts files in your Downloads folder into subfolders by file type.

## What It Does

Scans a target folder and automatically moves files into organized subfolders:

| Folder | File Types |
|---|---|
| Images/ | .jpg .jpeg .png .gif .svg .webp |
| Documents/ | .pdf .docx .txt .md .xlsx |
| Code/ | .py .c .cpp .js .html .css |
| Archives/ | .zip .tar .gz .rar |
| Audio/ | .mp3 .wav .flac |
| Video/ | .mp4 .mkv .mov |
| Installers/ | .deb .exe .dmg .AppImage |
| Other/ | Anything not listed above |

Every file move is logged with a timestamp to organizer.log inside the project folder.

## Requirements

- Python 3.6 or higher
- No external dependencies — standard library only

## Usage

Run from anywhere using the full path:

    python3 ~/projects/file-organizer/organizer.py

By default the script targets your Downloads folder.
To target a different folder, change the path in the if __name__ == "__main__" block.

## Customization

Edit config.py to add or remove file types and destination folders.
No changes to the main script needed.

## Project Structure

    file-organizer/
    ├── organizer.py      # Main script
    ├── config.py         # File type mappings
    ├── README.md         # This file
    └── requirements.txt  # No external dependencies

## Author

John Miller