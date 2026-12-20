"""Funniest One-Line Alarm Clock Review -- one-line entry (program/v1).

Writes ONE review line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.

The line is written as the blurb printed on the snooze button itself,
so it opens with the five stars a review would carry and then earns
them the hard way. It is about THIS clock, not mornings in general:
the bedside glow that is still on at 3 a.m., the exact 6:30 shriek,
and the nine minutes a snooze press actually buys. One courtroom
metaphor runs through all three beats -- the glow judges, the alarm
screams the verdict, and snooze is only a stay of execution -- so
the punchline is set up by the first clause and paid off by the
last, with no stock Monday-hating gag anywhere in it. Every part
does work: stars say "review", 3 a.m. and 6:30 say "this clock",
and "stay of execution" turns the snooze button from a comfort
into a legal reprieve that expires in nine minutes.
"""

import os
import sys

ENTRY = (
    "★★★★★ — its 3 a.m. glow judges me all night, 6:30 screams "
    "the verdict, and snooze is a nine-minute stay of execution."
)

MAX_LEN = 140


def validate(text):
    if not (1 <= len(text) <= MAX_LEN):
        raise ValueError("entry length %d outside 1-%d" % (len(text), MAX_LEN))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def describe(text):
    """One-line log summary: length plus the beats the joke relies on."""
    beats = [w for w in ("3 a.m.", "6:30", "verdict", "stay of execution")
             if w in text]
    return "%d chars, beats: %s" % (len(text), ", ".join(beats))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    text = validate(ENTRY)
    if "--check" in argv:
        print("entry OK: %s" % describe(text))
        print(text)
        return 0
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print("wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
