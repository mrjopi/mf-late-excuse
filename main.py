#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $OUTPUT_PATH when set, for local verification).
Deterministic: the same bytes on every run. The entry is one sentence,
139 characters, within the 1-199 character gate.
"""

import os

ENTRY = "Sorry I'm late \u2014 I stopped to help a magician find his rabbit, found it in my jacket pocket, and now I'm legally the rabbit until Thursday."


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
