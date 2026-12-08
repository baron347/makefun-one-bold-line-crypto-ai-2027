import os


def main():
    line = (
        "By September 2027, an autonomous AI agent will execute a single "
        "signed $1 billion on-chain treasury transfer that anyone can audit."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
