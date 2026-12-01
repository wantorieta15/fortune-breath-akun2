#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry (handle: wantorieta15).

Writes exactly one fortune line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(``/output`` when the variable is unset). The line is frozen: before
writing, the script hashes the line and checks it against the pinned
SHA-256 digest, then hashes the file again after writing, so the
submitted text cannot drift by accident. Pure standard library only.
"""

import hashlib
import os

ENTRY = "The Wi-Fi will fail and the meeting will run long, yet you will still be exactly where the quiet finds you."
ENTRY_SHA256 = "9e9784ddfc76461ceafcfcfd43144b64a16e47b20fdf49be27cbf18187a3d90f"
LIMIT = 200


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run():
    text = ENTRY
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(text), LIMIT)
        )
    if _digest(text) != ENTRY_SHA256:
        raise ValueError("entry text drifted from frozen SHA-256")
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        saved = handle.read()
    if _digest(saved) != ENTRY_SHA256:
        raise ValueError("written entry.txt does not match frozen SHA-256")
    print("wrote %s (%d chars)" % (target, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
