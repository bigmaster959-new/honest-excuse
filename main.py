"""One line: the honest excuse for missing a deadline.

First draft, written to be culled in public:
- I was waiting for motivation, and it clocked out before I did.
- I did the easy ninety percent three times because the last
  ten percent kept asking questions.
- My calendar said I had all week, so I believed it for longer
  than the week lasted.
- I kept polishing the first slide because the rest of the deck
  was still a rumour.
- I said yes to three quick favours and became everyone's
  deadline except my own.
- I budgeted three hours, spent two dreading it professionally,
  and now I am asking the deadline for a loan.

The tomorrow-me line was clean, but a little too familiar: it
is the excuse about excuses, and a boss has heard its cousins.
Second draft, closer to the actual week:
- I was eighty percent done for four days, which is just
  stuck wearing a progress report.
- I spent two days making it look manageable in a spreadsheet
  instead of managing it.
- I did everything around the task, inbox and meetings and
  renaming the file, hoping the task would take the hint.
- I kept calling it almost done because admitting I was stuck
  sounded like extra work.

That last one is the confession with a pulse. Almost done is
the status people hide inside, and stuck is the small true
word underneath it. The deadline calling the bluff gives the
line its turn without turning it into a complaint.

Final polish: finally goes, just stays. Finally explains the
timing; just makes the deadline sound like it has only now
lost patience, which is funnier and more boss-shaped. The
em dash holds the confession apart from the verdict, so the
last five words land flat instead of trailing off.
"""

import os
import sys

EXCUSE = (
    "Honestly, I kept saying 'almost done' because admitting "
    "I was stuck felt like extra work — and the deadline "
    "just called my bluff."
)

LIMIT = 280
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("the excuse came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    text.encode("utf-8")


def main():
    validate(EXCUSE)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != EXCUSE:
        raise ValueError("what landed on disk is not the chosen line")
    validate(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
