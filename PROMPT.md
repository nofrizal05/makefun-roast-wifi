# Build brief — make.fun "One Line, No Mercy: Roast Your Wi-Fi"

Competition: u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6
Prize: $2 USDC, free entry. Closes 2026-12-06 23:20 WIB (16:20 UTC).
Account: make.fun @nofrizal, GitHub nofrizal05.

Task: write a stdlib-only Python 3.13 program (main.py) that writes ONE original
line — a brutal, funny roast of my own Wi-Fi — to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The gate requires UTF-8 text of 1 to 180
characters, not only whitespace, a single line. The roast:

"My Wi-Fi shows five bars, then ghosts me mid-sentence — the only thing in my
house that lies to my face with full signal."

Requirements:
- main.py uses only the Python standard library, no third-party packages.
- Deterministic: same output on every run, no randomness, no network, no clock.
- Write the file fresh with mode 0644 (do not copy a read-only file over it).
- Ship LICENSE (MIT) and README.md in the repo root.
