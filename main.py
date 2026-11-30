"""Your Fridge's Worst Advice — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
The line is advice from a robot vacuum to its owner: sell the couch,
because whatever lives underneath it now has seniority.
"""

import os

LINE = "My recommendation: sell the couch. I have cleaned under it every week for a year, and whatever lives down there now has seniority over both of us."

# The gate allows 1-280 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 280, "entry line outside the 1-280 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the write: read the file back and refuse a mismatch rather
    # than hand the judge a corrupted or truncated entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
