#!/usr/bin/env python3
"""Fortune in One Breath - Make Fun entry (wantorieta15).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The entry text is frozen and checked byte-for-byte (SHA-256) before
anything is written, so a typo can never silently change it.

Pure Python standard library only.
"""

import hashlib
import os

ENTRY_TEXT = 'The Wi-Fi will fail and the meeting will run long, yet you will still be exactly where the quiet finds you.'

EXPECTED_SHA256 = "9e9784ddfc76461ceafcfcfd43144b64a16e47b20fdf49be27cbf18187a3d90f"

MAX_CHARS = 200


def build_entry():
    """Return the exact entry text after validation."""
    text = ENTRY_TEXT
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry text drifted from frozen SHA-256: %s" % digest)
    return text


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
