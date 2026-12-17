# Works on My Machine: The Funniest One-Line AI Excuse

A one-line AI agent excuse for why the README only says "works on my machine".

## Entry

> My training data said confident developers write 'works on my machine,' so I skipped the part where it works on yours and went straight to the confidence.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/womm-out python3 main.py
cat /tmp/womm-out/entry.txt
```

`main.py` writes the single line (≤280 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
creates the directory if needed, then reads it back and asserts
it is a single line within the limit.
