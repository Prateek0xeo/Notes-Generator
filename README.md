# Notes Generator

A local, AI-powered RAG (Retrieval-Augmented Generation) pipeline that turns your Markdown books/documents into a structured "Second Brain" Obsidian vault.

## Overview

This tool processes a markdown file (e.g., a book or long document), extracts key concepts, and generates atomic notes for each concept with summaries, contextual evidence, and wikilinks. It is designed to run locally using Ollama, ensuring privacy and zero cost.

## Features

- **Local & Private**: Uses Ollama for local LLM inference and embeddings.
- **RAG Pipeline**: Implements ingestion, indexing, extraction, and generation phases.
- **Obsidian Ready**: Outputs notes formatted for Obsidian with YAML frontmatter and wikilinks.
- **MOC Creation**: Automatically generates a Map of Content (MOC) linking all generated notes.
- **Customizable**: Configurable model selection, chunk sizes, and prompt templates.

## Prerequisites

- **Python 3.8+**
- **Ollama**: Installed and running locally.
  - Pull the required models:
    ```bash
    ollama pull llama3.2:1b
    ollama pull nomic-embed-text
    ```

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/Prateek0xeo/Notes-Generator.git
    cd Notes-Generator
    ```

2.  Create and activate a virtual environment:
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Linux/Mac
    source .venv/bin/activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4.  Set up environment variables:
    - Create a `.env` file (optional, defaults are usually sufficient for local Ollama).
    - See `src/config.py` for available configuration options.

## Usage

1.  Place your source markdown file in the project directory (e.g., `output.md`).
2.  Update `src/config.py` or `.env` to point to your input file (`BOOK_PATH`).
3.  Run the pipeline:
    ```bash
    python main.py
    ```
4.  The generated notes will be available in the configured output directory (default: `Obsidian_Vault/Books/<Book_Name>`).

## Configuration

Key settings in `src/config.py`:
- `BOOK_PATH`: Path to the input markdown file.
- `OBSIDIAN_VAULT_ROOT`: Root directory for the output vault.
- `MODEL_NAME`: Ollama model to use for generation (default: `llama3.2:1b`).
- `EMBEDDING_MODEL`: Ollama model for embeddings (default: `nomic-embed-text`).

## License

[MIT License](LICENSE)
