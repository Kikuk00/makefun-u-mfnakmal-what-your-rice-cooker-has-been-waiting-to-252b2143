"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line, in the voice of the family rice cooker, to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The entry is a fixed, deterministic string: no input, no network, no
randomness, no file reads. The program validates the line before writing
it and re-validates the file after writing it, so a broken entry can
never be produced silently.
"""

import os

LINE = "I've boiled ten thousand pots of rice for this family and not once has anyone asked how MY day was."

MAX_CHARS = 140


def validate(text: str) -> None:
    """Check *text* against the competition gate.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace. This also rejects control characters other than the
    single trailing newline and any leading/trailing whitespace, so the
    written file is exactly one clean line.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip() + "\n":
        raise ValueError("line must have no leading/trailing whitespace except one trailing newline")
    body = text[:-1]
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be exactly one line")
    if any((ord(ch) < 32 and ch != "\n") or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    text = LINE + "\n"
    validate(text)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))

    # Re-read the written file and re-validate it byte-for-byte.
    with open(path, "rb") as f:
        written = f.read()
    decoded = written.decode("utf-8")
    validate(decoded)
    assert decoded == text, "written file does not match the entry line"


if __name__ == "__main__":
    main()
