from llama_index.llms.ollama import Ollama
from llama_index.core import Settings
from src.config import MODEL_NAME, REQUEST_TIMEOUT

def get_key_concepts(index, num_concepts=20):
    """
    Uses the local Ollama LLM to query the index and extract key concepts.
    """
    print(f"Initialize Ollama LLM ({MODEL_NAME}) for extraction...")
    llm = Ollama(model=MODEL_NAME, request_timeout=REQUEST_TIMEOUT, additional_kwargs={"num_ctx": 2048})
    Settings.llm = llm

    query_engine = index.as_query_engine()

    prompt = (
        f"Identify the {num_concepts} most important unique concepts, mental models, or key themes "
        "discussed in this book. Return ONLY a Python list of strings. "
        "Example: ['Concept A', 'Concept B', 'Concept C']. "
        "Do not include any other text."
    )
    
    print("Querying for key concepts (this may take time locally)...")
    response = query_engine.query(prompt)
    
    response_text = response.response.strip()
    
    try:
        import ast
        # Clean up code block markers if present
        cleaned_text = response_text.replace("```python", "").replace("```", "").strip()
        concepts = ast.literal_eval(cleaned_text)
        if isinstance(concepts, list):
            return concepts
        else:
            print(f"Unexpected response format: {response_text}")
            return []
    except Exception as e:
        print(f"Failed to parse concepts: {e}. Raw response: {response_text}")
        return []
