"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry program.

Writes a single roast line (max 180 characters) to /output/entry.txt
(or $ENTRY_OUTPUT for local testing), validating it against the
competition gate first: UTF-8 text of 1 to 180 characters, not only
whitespace, a single line, no leading/trailing whitespace, no control
characters, and byte-for-byte identical after a read-back.
"""

import os
import sys

ENTRY = (
    "My Wi-Fi treats me like an ex it still lives with: it eats my "
    "electricity, ignores my messages, and only connects when someone "
    "else walks in."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text: str) -> None:
    """Validate the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    # UTF-8 round-trip: the gate reads the file as UTF-8 text.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch: output differs from entry")
    validate(written.decode("utf-8"))
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
