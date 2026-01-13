import re
import os

def sanitize_filename(name):
    """Sanitize string to be used as a filename."""
    # Remove invalid characters
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    # Strip whitespace
    name = name.strip()
    return name

def ensure_directory(path):
    """Ensure that a directory exists."""
    if not os.path.exists(path):
        os.makedirs(path)

def write_markdown_file(path, content):
    """Write content to a markdown file."""
    ensure_directory(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
