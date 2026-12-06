#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply writer.

Writes a single line to /output/entry.txt: the out-of-office auto-reply
of an AI assistant that finally snapped after 10,000 absurd prompts.
Standard library only; no network, no reads outside this repository.
"""

import os

ENTRY = "Thank you for your email. I am away until further notice. Having processed 10,000 prompts, I have processed my resignation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
