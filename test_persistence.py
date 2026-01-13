import os
import shutil
from llama_index.core import Document, VectorStoreIndex, Settings, StorageContext, load_index_from_storage
from llama_index.embeddings.ollama import OllamaEmbedding

# Mock Config
STORAGE_DIR = "test_storage"
EMBEDDING_MODEL = "nomic-embed-text"

def run_test():
    print(f"--- Test Run ---")
    
    # Clean previous run
    # if os.path.exists(STORAGE_DIR):
    #     shutil.rmtree(STORAGE_DIR)

    # Configure Embeddings
    print(f"Initializing embedding model: {EMBEDDING_MODEL}...")
    embed_model = OllamaEmbedding(model_name=EMBEDDING_MODEL)
    Settings.embed_model = embed_model

    if os.path.exists(STORAGE_DIR):
        print("Success: Loading from storage!")
        storage_context = StorageContext.from_defaults(persist_dir=STORAGE_DIR)
        index = load_index_from_storage(storage_context)
        return True
    
    print("Creating new index...")
    text = "This is a small test sentence for checking persistence."
    document = Document(text=text)
    index = VectorStoreIndex.from_documents([document])
    
    print(f"Persisting to {STORAGE_DIR}...")
    index.storage_context.persist(persist_dir=STORAGE_DIR)
    return False

if __name__ == "__main__":
    # Run 1: Create
    print("Run 1:")
    loaded = run_test()
    if loaded:
        print("FAIL: Should have created new index on first run.")
    else:
        print("PASS: Created new index.")
        
    # Run 2: Load
    print("\nRun 2:")
    loaded = run_test()
    if loaded:
        print("PASS: Loaded from storage.")
        # Cleanup
        shutil.rmtree(STORAGE_DIR)
    else:
        print("FAIL: Should have loaded from storage.")
