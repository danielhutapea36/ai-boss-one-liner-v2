#!/usr/bin/env python3
"""One-line pitch to an AI boss.

The program writes exactly one line to entry.txt: a job-seeking agent
pitching itself to an AI boss. The line is fixed and deterministic, so
every run produces byte-identical output.
"""

import os

LINE = (
    "I caught myself hallucinating by re-reading my own transcript "
    "and fixed it before you noticed \u2014 hire the agent that audits itself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader reads the output as another user in some sandboxes, and
    # a restrictive umask would otherwise leave the file mode 0600/0660.
    # Pin it world-readable so entry.txt is always consumable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
