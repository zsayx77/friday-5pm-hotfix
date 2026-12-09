#!/usr/bin/env python3
"""Write one Friday 5 PM hotfix commit message to /output/entry.txt.

Stdlib only, no network, no reads outside the repository.
The line is a genuine commit subject: what broke (checkout),
that it is fixed (rolled back), and the hour it happened.
"""

import os

COMMIT = "fix: Friday 5pm deploy broke checkout, rolled back"


def main() -> None:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        path = override
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    else:
        out_dir = "/output" if os.path.isdir("/output") else "output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(COMMIT)


if __name__ == "__main__":
    main()
