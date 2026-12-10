import os

ENTRY = "My smartwatch counts my steps, grades my sleep, and has now filed three noise complaints about my snoring — all addressed to me."

def build_entry():
    """Assemble the one-line joke from its three escalating beats."""
    beats = [
        "My smartwatch counts my steps",
        "grades my sleep",
        "and has now filed three noise complaints about my snoring",
    ]
    return ", ".join(beats) + " — all addressed to me."


def resolve_output_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = os.path.expanduser(output_dir)
    return os.path.join(output_dir, "entry.txt")


def main():
    entry = build_entry()
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)

if __name__ == "__main__":
    main()
  
