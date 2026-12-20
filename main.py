"""Funniest one-line excuse for forgetting a birthday.

The task: write exactly one line, 1-200 characters, non-empty, to
/output/entry.txt. The line is an excuse for forgetting someone's
birthday. Judging is pairwise, in this order: on-subject excuse,
funniest, most human, most original, overall strength. Length for
its own sake earns nothing.

How the line was chosen: 38 candidates were written across five
angles (a specific trivial thing escalating, reversed logic, a
too-honest confession, wrong-person embarrassment, and a weird
personal ritual failing), then eliminated pairwise against the
judge brief until four finalists remained: eating a banana with
the date written on it, the date filed under an old haircut,
panicking and choosing to be even later, and pride using up all
the remembering. The banana line beat the old-haircut line in the
final because both are original and human, but the banana setup
promises a system and the ending eats the system, so the laugh
lands in the final clause. Five polish variants were compared;
the chosen wording keeps the effort in the setup ("so determined
not to forget") because good intentions make eating the evidence
funnier, and it stays deadpan instead of labelling itself stupid.

Saturated tropes deliberately avoided, because a crowded board
punishes familiar ideas on originality: already celebrated,
celebrated in a dream or early, calendar excuses, cake in a car,
a card hidden somewhere safe, future or past me, filed or marked
as sent, unsent texts, reminders and alarms, 364 days early,
surprise parties, gift burglars, junk drawers, dentists, and
leap years. The winning line uses none of those words or shapes:
it is one concrete, slightly absurd, believable confession with
the punch at the end, in a single breath.

Final entry: 111 characters, one line, no newline inside it.
"""

import os

ENTRY = (
    "I was so determined not to forget your birthday that I wrote "
    "it on a banana, then ate the banana for breakfast."
)


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be empty"
    assert chr(10) not in ENTRY, "entry must be exactly one line"
    assert chr(13) not in ENTRY, "entry must be exactly one line"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + chr(10))
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + chr(10))
    print(target)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
