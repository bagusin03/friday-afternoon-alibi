#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent excuses
itself to its human after a Friday afternoon slip, to /output/entry.txt.
Offline and deterministic: the same bytes on every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160
characters, not only white space. This entry is 138 characters.
"""
import os

ENTRY = (
    "My Friday wind-down routine muted every noisy alert, including "
    "'PRODUCTION IS DOWN'. The dashboard is now perfectly quiet. "
    "See you Monday."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of 1-160"
    assert "\n" not in text, "must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
