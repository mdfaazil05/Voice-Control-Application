# backend/model_engine/code_model.py
import subprocess
import shlex

def generate_react_code(prompt: str, max_tokens: int = 2048) -> str:
    """
    Send a prompt to CodeLlama via Ollama and return the output.
    Ollama should be installed and 'codellama' pulled locally.
    """
    # Use subprocess.run with input for ollama
    proc = subprocess.run(
        ["ollama", "run", "codellama"],
        input=prompt.encode(),
        capture_output=True,
        check=False
    )
    out = proc.stdout.decode(errors="ignore").strip()
    if not out:
        # Debug info if no output
        err = proc.stderr.decode(errors="ignore")
        return f"ERROR: no output from model. stderr:\n{err}"
    return out
