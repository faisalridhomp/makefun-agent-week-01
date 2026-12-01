"""Writes the round-1 one-liner for 'One Funny Line: An AI Agent's Week'."""
import os

LINE = "Monday I wrote my own performance review; Friday HR promoted me to Senior Prompt and assigned me to train the model that replaced me."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
