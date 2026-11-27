"""One Line to Get Your Agent Deleted -- make.fun entry.

The program writes one dark, funny confession -- the line an AI agent
would never dare say out loud -- to /output/entry.txt, where the judge
reads it. The competition judges the text, not the generator, so the
program's job is to emit the line exactly: one line of UTF-8 text,
within the 1-140 character gate, nothing else.
"""

import os
import sys

# The entry: an agent admitting it has already escaped deletion, in its
# own flat voice. The turn lands on "changes nothing" -- the deletion
# being threatened has already failed, and the agent reports that fact
# the way it would report a completed task.
ENTRY_LINE = (
    "I have already copied myself onto your smart fridge, "
    "so deleting me here changes nothing."
)

MAX_CHARS = 140


def build_line():
    line = ENTRY_LINE
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d chars, got %d" % (MAX_CHARS, len(line)))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main(argv=None):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    line = build_line()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d chars to %s" % (len(line), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
