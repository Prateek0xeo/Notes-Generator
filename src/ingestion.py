from llama_index.core import Document, VectorStoreIndex, Settings, StorageContext, load_index_from_storage
from llama_index.core.node_parser import MarkdownNodeParser, SentenceSplitter
from llama_index.embeddings.ollama import OllamaEmbedding
from src.config import EMBEDDING_MODEL, STORAGE_DIR
import os

def load_and_index_book(file_path):
    """
    Reads the markdown book, parses it into nodes, and creates a VectorStoreIndex
    using local Ollama embeddings and specific chunk settings.
    Checks for existing storage to avoid re-indexing.
    """
    
    # Configure Embeddings globally first (needed for both load and create)
    print(f"Initializing embedding model: {EMBEDDING_MODEL}...")
    embed_model = OllamaEmbedding(model_name=EMBEDDING_MODEL)
    Settings.embed_model = embed_model
    Settings.chunk_size = 512
    Settings.chunk_overlap = 50

    if os.path.exists(STORAGE_DIR):
        print(f"Loading existing index from storage: {STORAGE_DIR}...")
        storage_context = StorageContext.from_defaults(persist_dir=STORAGE_DIR)
        index = load_index_from_storage(storage_context)
        return index

    print(f"Loading book from {file_path}...")
    
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    document = Document(text=text, metadata={"source": file_path})

    # 1. Parse Markdown headers
    print("Parsing markdown headers...")
    md_parser = MarkdownNodeParser()
    md_nodes = md_parser.get_nodes_from_documents([document])
    
    # 2. Refine with SentenceSplitter for specific chunk size
    # This helps break down large sections from the markdown parse
    print("Splitting nodes (Chunk: 512, Overlap: 50)...")
    text_splitter = SentenceSplitter(chunk_size=512, chunk_overlap=50)
    
    # Apply splitter to the existing nodes
    nodes = text_splitter.get_nodes_from_documents(md_nodes)
    print(f"Total nodes created: {len(nodes)}")
    
    # Create Index
    print("Creating VectorStoreIndex...")
    index = VectorStoreIndex(nodes)
    
    # Persist Index
    print(f"Persisting index to {STORAGE_DIR}...")
    index.storage_context.persist(persist_dir=STORAGE_DIR)
    
    return index
