"""Module docstring for the make.fun contest entry."""

import os

MAX_CHARS = 200

ENTRY_TEXT = (
    "By 2027, AI models will run paid inference loops directly through "
    "self-custodial treasuries, turning background scripts into tiny, "
    "self-funding micro-businesses."
)


def main():
    """Validate entry text and write to output file."""
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"ENTRY_TEXT length must be between 1 and {MAX_CHARS} characters"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
        
    os.chmod(output_path, 0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
