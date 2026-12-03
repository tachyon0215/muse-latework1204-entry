"""Entry for make.fun: One Line Only - The Late-for-Work Excuse Contest.

Writes the single selected excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line was picked from several drafts against the published judge brief:
it must read as a real excuse for lateness, land its laugh through a twist,
sound sayable at the office door, stay tight, and avoid the traffic / alarm
/ flat-tyre standards.
"""

import os

# The excuse itself, kept in two halves so the setup and the toll stay
# readable side by side. The joke is the ransom, not the commute: the house
# itself kept the worker in, and the price of leaving was one unskippable ad.
OPENING = "Sorry I'm late — my smart home locked me in for unpaid rent"
TOLL = "only let me out after I watched a thirty-second ad."


def compose() -> str:
    """Join the setup and the toll into the single entry line."""
    return f"{OPENING} and {TOLL}"


def check(line: str) -> None:
    """Guard the contest gate locally: one line, 1..120 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, "entry must fit the 120 character cap"
    assert line.strip(), "entry must not be blank"


def main() -> None:
    line = compose()
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
