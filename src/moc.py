import os
from src.utils import sanitize_filename, write_markdown_file

def create_moc(book_title, generated_files, output_folder):
    """
    Creates a Map of Content (MOC) file that links to all generated notes.
    """
    print(f"Creating MOC for {book_title}...")
    
    moc_title = f"_MOC_{sanitize_filename(book_title)}"
    filename = f"{moc_title}.md"
    filepath = os.path.join(output_folder, filename)
    
    # Simple sorting
    generated_files.sort()
    
    links = "\n".join([f"- [[{f.replace('.md', '')}]]" for f in generated_files if f != filename])
    
    content = f"""---
tags: [moc, book]
---

# Map of Content: {book_title}

## Auto-Generated Concepts
{links}
"""
    write_markdown_file(filepath, content)
    print(f"MOC created at {filepath}")
    return filepath
