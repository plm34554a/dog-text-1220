#!/usr/bin/env python3
"""Write one funny text message from a dog to its owner."""

import os
import stat

TEXT = (
    "per my last bark: the mailman returned, I defended the whole house alone, "
    "and my cheese tax is 4 minutes overdue. The squirrel is my lawyer now."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-160 characters; this line is 144, safely inside.
    assert 1 <= len(TEXT) <= 160
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
