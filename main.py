#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of my own Wi-Fi network to entry.txt in the
grader's output directory. Standard library only, deterministic, no network,
no randomness, no clock.
"""

import os

ROAST = (
    "My Wi-Fi shows five bars, then ghosts me mid-sentence \u2014 "
    "the only thing in my house that lies to my face with full signal."
)


def main() -> None:
    # The gate accepts 1 to 180 characters of UTF-8 text, not only whitespace.
    # Fail loudly here rather than ever handing the grader an invalid line.
    if not (1 <= len(ROAST) <= 180) or not ROAST.strip():
        raise SystemExit("roast must be 1-180 characters, not only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write a fresh file (never copy a read-only file over it) with mode 0644.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (ROAST + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
