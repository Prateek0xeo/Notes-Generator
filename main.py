import os
import sys
from src.config import BOOK_PATH
from src.ingestion import load_and_index_book
from src.extraction import get_key_concepts
from src.generation import generate_notes_for_concepts
from src.moc import create_moc

def main():
    print("=== Book-to-Obsidian RAG Pipeline (Local Ollama Edition) ===")
    
    # No API Key check needed for Ollama
        
    if not os.path.exists(BOOK_PATH):
        print(f"ERROR: File not found: {BOOK_PATH}")
        sys.exit(1)
        
    # Phase 1: Ingestion
    print("\n--- Phase 1: Ingestion (Local) ---")
    index = load_and_index_book(BOOK_PATH)
    
    # Phase 2: Extraction
    print("\n--- Phase 2: Knowledge Extraction (Local) ---")
    concepts = get_key_concepts(index, num_concepts=20) 
    print(f"Identified {len(concepts)} concepts: {concepts}")
    
    if not concepts:
        print("No concepts found or parsed. Exiting.")
        sys.exit(0)
    
    book_title = "My Analyzed Book" # Default or derived
    # Try to derive nicely
    if "output" in BOOK_PATH.lower():
         book_title = "Processed Output"
    else:
         book_title = os.path.basename(BOOK_PATH).replace(".md", "").replace("_", " ").title()

    # Phase 3: Generation
    print("\n--- Phase 3: Note Generation (Local) ---")
    generated_files, output_folder = generate_notes_for_concepts(index, concepts, book_title)
    
    # Phase 4: MOC
    print("\n--- Phase 4: MOC Creation ---")
    create_moc(book_title, generated_files, output_folder)
    
    print("\n=== Pipeline Complete ===")
    print(f"Output available in: {output_folder}")

if __name__ == "__main__":
    main()
