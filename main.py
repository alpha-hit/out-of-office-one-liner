#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown (make.fun, $2, free).

A deterministic, stdlib-only program that writes the sharpest single-sentence
out-of-office auto-reply to $MAKEFUN_OUTPUT_DIR/entry.txt.

Three ORIGINAL candidates were drafted in-session (WIN METHOD) and only the
sharpest was submitted:

  A (CHOSEN): "I'm out of the office until Monday, and this auto-reply has
     already answered 312 emails today, declined 14 meetings on my behalf,
     and filed a formal complaint with HR about its workload."
     32 words, 186 chars. Wins because the twist is the sharpest of the
     three: the auto-reply itself is the overworked employee, and it has
     escalated to HR. Two concrete numbers (312 emails, 14 meetings) make
     it specific, and it is the tightest of the three lines.

  B (rejected): "I'm away until Thursday, so your email is currently number
     214 in my inbox, wedged between a meeting I declined twice and a
     password-reset link from 2019 that I am still, technically, planning
     to use." 35 words. Specific and funny, but the twist (an old password
     link) is milder than A's HR complaint, and the inbox-queue image is a
     familiar one.

  C (rejected): "I'm out of the office until Friday, and your email will be
     answered by whoever loses rock-paper-scissors in the office kitchen on
     my first morning back - current odds favour Dave from Accounts, who has
     never won anything." 38 words. Names a person and has a good twist,
     but it is the longest of the three and the rock-paper-scissors premise
     takes a beat longer to land than A's complaint.

The numbers in the chosen line are the program's own constants, asserted
below so the line can never drift: 312 emails answered, 14 meetings
declined, return day Monday.
"""

import os
import re

# --- The chosen line, built from its named parts ---------------------------
RETURN_DAY = "Monday"
EMAILS_ANSWERED = 312
MEETINGS_DECLINED = 14

ENTRY = (
    f"I'm out of the office until {RETURN_DAY}, and this auto-reply has "
    f"already answered {EMAILS_ANSWERED} emails today, declined "
    f"{MEETINGS_DECLINED} meetings on my behalf, and filed a formal "
    f"complaint with HR about its workload."
)


WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")


def check_line(line):
    """Gate the line: one complete out-of-office sentence, pinned shape."""
    assert RETURN_DAY in WEEKDAYS, "return day is a working weekday"
    assert line.startswith(f"I'm out of the office until {RETURN_DAY}, "), "opens as an OOO reply"
    assert "auto-reply" in line, "the auto-reply is the actor"
    assert "312" in line and "14" in line, "both concrete numbers present"
    assert "HR" in line, "the HR-complaint twist is present"
    assert line.endswith("workload."), "ends on the twist"
    stripped = re.sub(r"\d+", "N", line)
    assert stripped.count(".") == 1 and stripped.endswith("."), "exactly one sentence"
    assert len(line.split()) == 32, "entry is exactly 32 words"
    assert len(line) == 186, "entry length pinned at 186 chars"
    return line


# --- Output -------------------------------------------------------------------
def main():
    line = check_line(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read-back verification: what was written is exactly the gated line.
    with open(out_path, "r", encoding="utf-8") as fh:
        assert fh.read() == line + "\n", "entry.txt round-trips byte-identical"
    print(line)


if __name__ == "__main__":
    main()
