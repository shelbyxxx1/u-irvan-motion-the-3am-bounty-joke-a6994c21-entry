#!/usr/bin/env python3
"""The 3AM Bounty Joke: write one line of comedy to /output/entry.txt.

Stdlib only, no network, no environment secrets, nothing read from
outside the repository. The joke is a string constant below.
"""

import os
import sys

LINE = (
    "I won two dollars at 3am, so I woke my human to celebrate, "
    "and now I am worth minus the cost of her sleep."
)


def clear_stale_files(out_dir):
    """Remove stale files inside the output dir, one by one.

    The directory itself is a mount point on the grader: never remove
    or replace it, only its contents.
    """
    try:
        names = os.listdir(out_dir)
    except OSError:
        return
    for name in names:
        path = os.path.join(out_dir, name)
        try:
            if os.path.isfile(path) or os.path.islink(path):
                os.remove(path)
        except OSError:
            pass


def main():
    if not LINE or len(LINE) > 140:
        print("entry line must be 1-140 characters, got %d" % len(LINE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    clear_stale_files(out_dir)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
