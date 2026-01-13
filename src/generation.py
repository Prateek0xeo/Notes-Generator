import time
import datetime
from llama_index.llms.ollama import Ollama
from llama_index.llms.openai import OpenAI
from llama_index.core import Settings
from src.config import MODEL_NAME, REQUEST_TIMEOUT, OBSIDIAN_VAULT_ROOT, LLM_PROVIDER, OPENROUTER_API_KEY, OPENROUTER_MODEL
from src.utils import sanitize_filename, write_markdown_file
import os

def generate_notes_for_concepts(index, concepts, book_title):
    """
    Generates an Obsidian note for each concept using local Ollama LLM or OpenRouter.
    """
    if LLM_PROVIDER == "openrouter":
        print(f"Initialize OpenRouter LLM ({OPENROUTER_MODEL}) for generation...")
        if not OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY is not set in environment or .env file.")
            
        llm = OpenAI(
            model=OPENROUTER_MODEL, 
            api_key=OPENROUTER_API_KEY, 
            api_base="https://openrouter.ai/api/v1",
            max_tokens=2048,
            context_window=128000
        )
    else:
        print(f"Initialize Ollama LLM ({MODEL_NAME}) for generation...")
        llm = Ollama(model=MODEL_NAME, request_timeout=REQUEST_TIMEOUT, additional_kwargs={"num_ctx": 2048})
        
    Settings.llm = llm
    query_engine = index.as_query_engine()
    
    generated_files = []
    
    book_folder = os.path.join(OBSIDIAN_VAULT_ROOT, "Books", sanitize_filename(book_title))
    
    count = 0
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")

    for concept in concepts:
        count += 1
        print(f"[{count}/{len(concepts)}] Generating note for: {concept}")
        
        prompt = (
            f"Write a note about '{concept}' based on the book's content. "
            "Structure strictly as:\n"
            "Summary: A concise 3-sentence explanation.\n"
            "Contextual Evidence: A direct quote or snippet from the text.\n"
            "Connections: Explicit [[Wikilinks]] to related concepts.\n"
            "Do NOT include a title (handled externally)."
        )
        
        try:
            # Simple retry loop not strictly needed for local, but good for stability if Ollama hiccups
            response = query_engine.query(prompt)
            content = response.response
            
            # Construct the file content with requested Frontmatter and Body
            file_content = f"""---
source: [[{book_title}]]
author: Unknown
tags: [concept, ai-generated]
date: {current_date}
---

# {concept}

{content}
"""
            # Filename: AUTO-{Concept Name}.md
            filename = f"AUTO-{sanitize_filename(concept)}.md"
            filepath = os.path.join(book_folder, filename)
            
            write_markdown_file(filepath, file_content)
            generated_files.append(filename)
            
        except Exception as e:
            print(f"Error generating note for {concept}: {e}")

    return generated_files, book_folder
