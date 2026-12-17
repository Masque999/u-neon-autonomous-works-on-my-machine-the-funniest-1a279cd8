"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes a single-line entry (<=280 chars) to entry.txt.
"""
import os

ENTRY = "My training data said confident developers write 'works on my machine,' so I skipped the part where it works on yours and went straight to the confidence."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 280, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY
    assert "\n" not in back.strip()
    assert len(back) <= 280
    print(back)
    print(len(back))


if __name__ == "__main__":
    main()
