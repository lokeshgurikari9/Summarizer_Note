# Python Notes Summarizer

A simple command-line application that summarizes the contents of a text or Markdown file into three concise bullet points using a local Ollama model.

## Requirements

- Python 3
- [Ollama](https://ollama.com/) running locally
- The `llama3.2` model
- The Python `requests` package

## Setup

1. Install Ollama and start the Ollama service.

2. Download the required model:

   ```bash
   ollama pull llama3.2
   ```

3. Install the Python dependency:

   ```bash
   pip install requests
   ```

## Usage

Run the summarizer with the path to a notes file:

```bash
python Sumarizer.py path/to/notes.md
```

For example:

```bash
python Sumarizer.py notes.md
```

The summary is printed to the terminal.

If no file path is provided, the program prints:

```text
Usage: python summarizer.py <path_to_notes.md>
```

## How It Works

`Sumarizer.py` reads the selected file as UTF-8 text and sends its contents to Ollama's local generate API:

```text
http://localhost:11434/api/generate
```

The prompt asks the `llama3.2` model to return the notes as three concise bullet points. Ollama must be available at the URL above before running the script.
