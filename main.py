#!/usr/bin/env python3
"""Late to work: the meeting that moved after it started.

Stock angles rejected: traffic, alarm clock, cat on the keyboard, train
delay, "my bed held me hostage", laptop updates, the dog ate my keys.
In a field of thousands those are the obvious joke, and the brief
favours an unexpected twist over a tired cliche.

Chosen angle is a derivative, recurring office pain: the calendar
invite that moves after the fact. The boss moved the 9:00 meeting to
8:30 at 8:47 -- seventeen minutes after the new start time -- so the
speaker was, provably, in the meeting the whole time, reading an agenda
whose only item accuses the room of being empty. The excuse is
ridiculous and believable at once: everyone has received that invite,
the times make the arithmetic undeniable (8:30 start, moved at 8:47,
originally 9:00), and it is harmless enough to say to the boss because
the joke lands on the calendar, not on anyone's competence.

Audit: one line, plain English, easy to say out loud, no wasted words.
Setup (the moved meeting) pays off in the quoted agenda line, which is
the punchline and the proof in the same breath. Length is checked in
code against the 140-character gate before anything is written.
"""

ENTRY = (
    "Sorry — I was in your 9:00 meeting that you moved to 8:30 at "
    "8:47, reading the agenda: 'Why is nobody here?'"
)
MAX_CHARS = 140


# Second-pass audit against the judge brief, in order:
# 1. Single line, funny excuse for being late to work: yes.
# 2. Setup and payoff: the moved invite is the setup; the quoted agenda
#    is the punchline, and it doubles as the alibi.
# 3. Original twist: calendar archaeology instead of transport or sleep,
#    the two piles every other entry will land in.
# 4. Tight and sayable: one breath, three clock times, no subordinate
#    clauses to trip over in front of a manager.
# 5. Relatable and harmless: anyone who has been moved-to-8:30-at-8:47
#    recognises it; nobody is accused of anything worse than scheduling.
# The three times must stay mutually consistent (9:00 original, 8:30 new
# start, moved at 8:47) or the joke's arithmetic collapses, so they are
# fixed in the string and the gate length is checked before writing.

import sys


def validate(text: str) -> None:
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    text.encode("utf-8")  # gate requires valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
