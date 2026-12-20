"""Self-Incriminating Bug Lines: The Long Comedy Jam — make.fun entry."""

import os

ENTRY = "Site is down since I cleaned up production by deleting the folder clearly named DO_NOT_DELETE"


def check_entry(text):
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text) <= 160, f"entry is {len(text)} chars, over the 160 cap"
    assert text.strip() == text and text, "entry must be non-empty, unpadded"
    assert not text.endswith("."), "subject lines read sharper without a full stop"


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
