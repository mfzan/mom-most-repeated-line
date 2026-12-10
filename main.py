#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — a make.fun entry.

The program writes exactly one line to /output/entry.txt: the sentence
my mom has repeated ten thousand times, word for word the way she says
it, in Indonesian, anchored on the one household object she guards most
jealously — the rice cooker (the "magic com").

Nothing else is written. The file is left world-readable (0644) so the
grader can collect it as another user.
"""

import os

LINE = "Nasi di magic com masih banyak, jangan masak lagi — nanti kebuang, sayang berasnya!"


def main():
    # Guard the competition gate before writing anything: the entry must
    # be one line of 1-200 characters, nothing else.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Only the file itself is chmodded — never the /output directory,
    # which is root-owned and merely writable.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
