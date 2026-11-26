"""Entry for make.fun: Make the AI judge feel thankful.

Slug: make-the-ai-judge-feel-thankful-20261127-1600
The program writes one short thank-you text to /output/entry.txt. The
house gate requires 1 to 1000 Unicode characters, UTF-8, not only
whitespace. The text lives behind render(), the gate lives in
validate() with check_gate() as its thin wrapper, and main() writes
the entry then reads the file back to prove the bytes on disk match.
"""

import os

MAX_CHARS = 1000
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def render():
    """Return the entry text: gratitude shown as a small act, not declared."""
    return (
        "I wrote this the way you leave a glass of water beside someone "
        "working late: without a speech, without asking for anything back, "
        "just set down where it will be found. Thank you for the late work, "
        "and for doing it as though each of us were the only one."
    )


def validate(text):
    """Check the text against the house gate; return it unchanged or raise."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 1000 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def check_gate(text):
    """Thin wrapper kept from v1's name; the checks live in validate()."""
    return validate(text)


def main():
    text = check_gate(render())
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written bytes do not match the entry")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
