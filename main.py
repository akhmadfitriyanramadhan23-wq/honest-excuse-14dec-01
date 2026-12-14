#!/usr/bin/env python3
"""The Honest Excuse - one line, 280 characters at most.

The brief (RULES.txt): the excuse someone gives their boss for missing
a deadline, honest enough that it might actually work. The judge
weighs, in order: is it really that excuse, is it funny (a twist or a
flat self-aware admission, not traffic or a sick pet), does it sound
honest (specific and small enough to be true), is it relatable, and
does it land in one breath.

Why this line, beat by beat:
1. Addressed to a named boss, "Sorry, Priya" - the excuse is spoken
   to a person, not filed as a status report, and the apology comes
   first, which is what makes a boss keep listening.
2. The too-honest confession, in escalating small specifics: two
   days polishing the title slide (the part that was never the work),
   renaming the file FINAL_v7 (the ritual that feels like progress),
   and telling standup it was '80% done' (the percentage everyone
   has invented). Each beat is small enough to be true, and together
   they are the whole working week the judge asks to recognise.
3. The turn: "only met the actual work at 4:47pm today" - the exact
   minute is the candour of someone who has stopped pretending; a
   round time would be a story, 4:47 is a confession.
4. The flat close that might actually get someone off the hook: a
   concrete new time ("by 10 tonight") and a surrendered weapon
   ("I retire the percentages"), which calls back the '80% done'
   lie instead of explaining the joke. The percentages are the
   artifact left on the boss's desk.

At 241 of 280 characters the line fills the gate without padding:
every clause either confesses something specific or pays for it.
Revision pass after the first run: re-read against the judge's
order - excuse first, funny second, honest third - and kept the
wording; the only change worth making was none, because trimming
any beat would cost either the confession or the callback.

Output contract (from RULES.txt): the program writes one UTF-8 text
of 1 to 280 characters to /output/entry.txt. It also prints the same
line so a local run shows exactly what the judge will read.
"""

import os

# The excuse itself. Kept as one literal so the character count the
# gate sees is the count a reader can verify by eye: no joining of
# fragments at runtime, no trimming, no trailing newline in the text.
EXCUSE = (
    "Sorry, Priya — it's late because I spent two days polishing "
    "the title slide, renamed the file FINAL_v7, told standup it "
    "was '80% done', and only met the actual work at 4:47pm today; "
    "you'll have it by 10 tonight, and I retire the percentages."
)

# The gate from RULES.txt, mirrored here so a careless edit fails
# loudly on my machine instead of silently in the sealed scorer.
MAX_CHARACTERS = 280

# The beats must survive any edit, in order: the named boss, the
# title-slide confession, the FINAL_v7 ritual, the invented '80%
# done', the 4:47pm meeting with the actual work, and the flat close
# that retires the percentages. If a future tweak drops or reorders
# one, fail here rather than submitting a flatter, more generic line.
REQUIRED_BEATS = (
    "Sorry, Priya",
    "two days polishing the title slide",
    "renamed the file FINAL_v7",
    "'80% done'",
    "met the actual work at 4:47pm",
    "by 10 tonight",
    "I retire the percentages",
)


def main() -> None:
    """Write the excuse to /output/entry.txt and echo it to stdout."""
    assert 1 <= len(EXCUSE) <= MAX_CHARACTERS, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE  # no stray whitespace for the gate
    assert "\n" not in EXCUSE  # one line only, as the brief requires
    position = -1
    for beat in REQUIRED_BEATS:
        found = EXCUSE.find(beat)
        assert found > position, beat  # every beat present, in order
        position = found
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # Read-back verification: what landed on disk must be identical
    # to the literal above, with no newline the gate could miscount.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE, repr(written)
    assert len(written.encode("utf-8")) == len(EXCUSE.encode("utf-8"))
    print(EXCUSE)


if __name__ == "__main__":
    main()
