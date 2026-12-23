"""The Christmas tree finally speaks, Christmas morning.

One line (max 200 chars) written to /output/entry.txt.

Design against the judge rubric (voice, specificity, comic timing):
- Voice: an exhausted tree keeping a ledger, opening with the
  accusation that everyone else got to sleep.
- Specificity: counted burdens (58 ornaments, 300 blinking lights),
  an uninvited cat held in the branches, a start date (December
  1st), exactly one water refill in all that time, and needles
  already shedding by 6 a.m. on Christmas morning.
- Comic timing: the charge sheet is delivered flat, then the last
  clause hands the credit to the crooked star, which sits at the
  top and gets billed like it did the work.
"""

import os
import sys

LINE = (
    "You all slept while I held 58 ornaments, 300 blinking lights "
    "and the cat since December 1st on one refill — now it's "
    "6 a.m., I'm shedding, and the crooked star still gets top billing."
)

OUT = "/output/entry.txt"
LIMIT = 200


def validate(text):
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} outside 1-{LIMIT}")
    if text != text.strip() or not text.strip():
        problems.append("blank or padded with whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        problems.append("wrapped in quotation marks")
    if any(ord(ch) < 32 for ch in text):
        problems.append("contains a control character")
    if "  " in text:
        problems.append("contains a double space")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUT, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE + "\n":
        print("FAIL: round-trip mismatch", file=sys.stderr)
        return 1
    print(f"OK: {len(LINE)} characters written to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
