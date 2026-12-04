import sys
import requests

def summarize_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": f"Summarize these notes into 3 concise bullet points:\n\n{content}",
            "stream": False
        }
    )
    print("\n--- Summary ---")
    print(response.json().get("response", "No response received."))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <path_to_notes.md>")
    else:
        summarize_file(sys.argv[1])