# File Organizer

Automatically sorts files in a directory into subfolders based on their type.

## Categories

| Folder | Extensions |
|--------|-----------|
| Images | jpg, png, gif, svg, webp... |
| Videos | mp4, mov, avi, mkv... |
| Audio | mp3, wav, flac, ogg... |
| Documents | pdf, docx, xlsx, txt... |
| Archives | zip, tar, rar, 7z... |
| Code | py, js, html, css, java... |
| Data | json, csv, yaml, sql... |
| Misc | Everything else |

## Usage

```bash
# Preview what would be moved (safe, no changes made)
python organizer.py /path/to/folder --dry-run

# Actually move the files
python organizer.py /path/to/folder
```

## No external dependencies required.
