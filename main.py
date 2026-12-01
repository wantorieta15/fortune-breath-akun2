#!/usr/bin/env python3
"""Fortune in One Breath entry for make.fun (handle: wantorieta15).

One fortune line, written verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line is frozen: the script hashes it and
compares it with the pinned digest before writing, so the submitted
text cannot change by accident. Pure standard library.
"""

import hashlib
import os

FORTUNE = "The Wi-Fi will fail and the meeting will run long, yet you will still be exactly where the quiet finds you."
FORTUNE_SHA256 = "9e9784ddfc76461ceafcfcfd43144b64a16e47b20fdf49be27cbf18187a3d90f"
MAX_LENGTH = 200


def main():
    line = FORTUNE
    broken = "\n" in line or "\r" in line
    too_long = len(line) > MAX_LENGTH
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    drifted = digest != FORTUNE_SHA256
    if broken:
        raise ValueError("entry must be a single line")
    if too_long:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(line), MAX_LENGTH)
        )
    if drifted:
        raise ValueError("entry text drifted from frozen SHA-256: %s" % digest)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as output:
        output.write(line)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as check:
        written = check.read()
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    if digest != FORTUNE_SHA256:
        raise ValueError("written entry.txt does not match frozen SHA-256")
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
