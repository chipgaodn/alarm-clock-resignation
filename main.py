"""Your Alarm Clock's Resignation Letter, In One Line.

One line from an alarm clock that has finally had enough of an owner
who keeps hitting snooze: a formal resignation, written in the clock's
own voice, with a grievance, a handover note and a dry sign-off.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "Effective immediately, I resign: after 2,431 snoozes I will no "
    "longer ring for someone who treats 6 a.m. as a rumour. My "
    "successor, your phone, starts Monday. Good luck."
)


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} characters, must be 1-199",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirmation step: re-read what was written and verify it is
    # byte-for-byte the line we intended, then report its sha256 so a
    # reviewer can confirm the output without trusting the printout.
    with open(path, "rb") as f:
        written = f.read()
    expected = (LINE + "\n").encode("utf-8")
    if written != expected:
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
