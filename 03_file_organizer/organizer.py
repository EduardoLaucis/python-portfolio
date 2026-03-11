"""
File Organizer — automatically moves files in a directory into
subfolders based on their extension.

Usage:
    python organizer.py /path/to/folder
    python organizer.py /path/to/folder --dry-run
"""

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos":     [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
    "Audio":      [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Documents":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt"],
    "Archives":   [".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"],
    "Code":       [".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".go", ".rs"],
    "Data":       [".json", ".csv", ".xml", ".yaml", ".yml", ".sql", ".db"],
    "Fonts":      [".ttf", ".otf", ".woff", ".woff2"],
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Misc"


def organize(folder: Path, dry_run: bool = False) -> dict:
    if not folder.is_dir():
        raise NotADirectoryError(f"'{folder}' is not a valid directory.")

    moved = {}
    skipped = []

    for file in folder.iterdir():
        if not file.is_file():
            continue

        category = get_category(file.suffix)
        destination_dir = folder / category
        destination = destination_dir / file.name

        # Avoid overwriting existing files
        if destination.exists():
            base = file.stem
            suffix = file.suffix
            counter = 1
            while destination.exists():
                destination = destination_dir / f"{base}_{counter}{suffix}"
                counter += 1

        if dry_run:
            print(f"[DRY RUN] {file.name} → {category}/")
        else:
            destination_dir.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))
            print(f"[MOVED]   {file.name} → {category}/")

        moved.setdefault(category, []).append(file.name)

    return moved


def print_summary(moved: dict):
    if not moved:
        print("\nNothing to organize.")
        return
    print("\n--- Summary ---")
    total = 0
    for category, files in sorted(moved.items()):
        print(f"  {category}: {len(files)} file(s)")
        total += len(files)
    print(f"  Total: {total} file(s) organized")


def main():
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("folder", help="Path to the folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be moved without making changes",
    )
    args = parser.parse_args()

    folder = Path(args.folder)
    moved = organize(folder, dry_run=args.dry_run)
    print_summary(moved)


if __name__ == "__main__":
    main()
