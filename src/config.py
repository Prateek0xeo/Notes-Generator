import os
from dotenv import load_dotenv

load_dotenv()

# Configuration for Local/OpenRouter Pipeline
LLM_PROVIDER = "openrouter" # Options: "ollama", "openrouter"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = "google/gemini-2.0-flash-001" # Cost-effective and fast

# Ollama Specifics
MODEL_NAME = "llama3.2:1b"
EMBEDDING_MODEL = "nomic-embed-text"
REQUEST_TIMEOUT = 120.0

BOOK_PATH = "output.md"
OBSIDIAN_VAULT_ROOT = r"C:\Users\Prateek Kumar\Documents\Obsidian Vault"
STORAGE_DIR = "storage"
