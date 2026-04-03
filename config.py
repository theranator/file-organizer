# config.py
# This file defines which file extensions belong in which folder.
# Keeping this separate from the main script means you can customize
# it without touching any of the actual logic.

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".md", ".xlsx"],
    "Code": [".py", ".c", ".cpp", ".js", ".html", ".css"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Video": [".mp4", ".mkv", ".mov"],
    "Installers": [".deb", ".exe", ".dmg", ".AppImage"],
}