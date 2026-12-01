"""One-funny-line entry: writes one short line to /output/entry.txt."""
import os


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    line = "Monday I wrote my own performance review; Friday HR promoted me to Senior Prompt and assigned me to train the model that replaced me."
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
