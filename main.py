#!/usr/bin/env python3
"""One line spoken by a suitcase right after the trip.

Writes exactly one line (1-160 UTF-8 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not available locally.
Only the contents of the output folder are cleaned; the folder itself is
never removed, because the grader mounts it.
"""

import os
import shutil

LINE = (
    "You sat on me to zip me over a snow globe, four unworn outfits "
    "and a damp swimsuit, then left me by the door for a week."
)


def output_dir() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = output_dir()
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
