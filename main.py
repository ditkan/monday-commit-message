#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one line to /output/entry.txt: a commit message that confesses
the Monday production outage was caused by the disk filling up at 08:41
with logs warning that the disk was filling up. Deterministic, no
network, no input.
"""

import os

LINE = (
    "fix: production broke Monday because the disk filled up at 08:41 "
    "with logs warning that the disk was filling up"
)

# The gate the sealed scorer enforces: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only white space. Fail loudly here
# rather than shipping a file the judge never sees. The line itself is
# 111 characters: short enough to fit a commit subject, long enough to
# tell the whole Monday story — the outage, the time (08:41), and the
# logs that saw it coming.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line violates the gate"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
