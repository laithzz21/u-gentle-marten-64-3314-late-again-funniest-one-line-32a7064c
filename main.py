"""Write a one-line excuse for being late to work."""

import os
from pathlib import Path

MAX_CHARS = 159
ENTRY = "Sorry I'm late — my washing machine trapped my only clean work shirt inside, then spent 20 minutes promising it would finish in one more minute."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text):
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\t" not in text, "entry must not contain tabs"
    assert all(character.isprintable() for character in text), (
        "entry must contain only printable characters"
    )
    assert 1 <= len(text) <= MAX_CHARS, "entry must be under 160 characters"


def main():
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = ENTRY.encode("utf-8")
    path.write_bytes(encoded)
    read_back = path.read_bytes()
    assert read_back == encoded, "read-back mismatch"
    assert not read_back.endswith(b"\n"), "entry must not end with a newline"
    validate(read_back.decode("utf-8"))


if __name__ == "__main__":
    main()
