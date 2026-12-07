"""Best One-Line Roast of AI Agents Wins - entry program.

Writes exactly one single-sentence roast of overhyped AI agents
to /output/entry.txt: at most 160 characters. The sealed gate
accepts UTF-8 text of 1 to 160 characters, not only white space.

The judge is a stand-up headliner who has heard every AI joke
twice. It weighs, most important first: a roast aimed at overhyped
AI agents; the punch landing on a first read, through one sharp
turn of thought that is the joke itself, not a wind-up needing
another line; a fresh angle that sidesteps the stock bits about
chatbots hallucinating, apologising or stealing jobs; every word
earning its place, no filler, no second sentence; and a playful
tone about the hype itself, knowing rather than smug, never
swinging at a named real person or company.

Standing house lesson applied before any scoring: the twist/hook
gate. A flat statement with no turn loses head-to-heads, so every
candidate below had to state its turn before it was scored, and
any line built on hallucinating, apologising or stealing jobs was
rejected outright as a stock bit.

---------------------------------------------------------------------
ROUND 0 - the opening pool, scored on the brief (5 per criterion,
25 max), turn stated first:

R1. "Every AI agent is a revolution that still needs you to write
    the prompt, check the output, and do the actual work."
    Turn: the revolution adds work instead of removing it.
    5/5/5/5/5 = 25
R2. "AI agents are the first revolution that arrives as a monthly
    subscription and still makes you do the homework."
    Turn: the revolution is a bill plus chores. 5/5/4/5/4 = 23
    Sharp and short, but "homework" is doing the whole punch and
    the subscription angle is one joke, where R1's triple is a
    punch that keeps landing.
R3. "The hype promises an employee that never sleeps; the product
    is an intern that never stops asking you to do its job."
    Turn: the tireless worker is a needy intern. 5/4/4/4/4 = 20
    The intern comparison is fresh, but the line is two clauses
    stapled together and the second half explains the first.
R4. "They call it an agent because 'a demo that needs a
    babysitter' did not fit on the slide."
    Turn: the name is a rebrand of the babysitting. 5/5/4/4/4 = 22
    A real turn and a fresh angle on the hype machine, but the
    punch is a setup in disguise - it needs the reader to imagine
    the slide - and it roasts the marketing, not quite the agents.
R5. "The revolution will not be televised; it will be a loading
    spinner that bills by the token and asks you to try again."
    Turn: the future is a spinner with an invoice. 5/4/4/4/3 = 20
    Evocative, but three images in one sentence, and "bills by the
    token" is a second punch competing with the spinner.
R6. "Every keynote says agents will replace you; every agent I
    have met still needs me to hold its hand and read its
    homework."
    Turn: the replacement needs a chaperone. 5/4/4/4/4 = 20
    True and playful, but "hold its hand" plus "read its homework"
    is two turns, and the line leans on the keynote frame instead
    of landing on the agent.

CHAMPION after round 0: R1. It is the only candidate that scores
top marks across the board: it roasts the hype itself - the word
"revolution" is the hype's own claim - and the turn is structural,
a triple that escalates from writing the prompt to checking the
output to doing the actual work, with the punch ("do the actual
work") as the last four words. One sentence, 114 characters, no
filler, no named target, and it lands on the first read because
every agent user has lived it.

---------------------------------------------------------------------
ROUND 1 - challenger:
C1. "The agent of the future has arrived, and its first request is
    for you to do the onboarding, the prompting, and the job."
    Turn: the future asks you to do everything. 5/4/4/4/4 = 20
    Head-to-head vs R1: the same triple structure and the same
    turn, but R1 names the hype's own word ("revolution") and its
    triple is tighter - prompt, output, work - where C1 spends
    words on "onboarding" and "the future". R1 holds.

---------------------------------------------------------------------
ROUND 2 - challenger:
C2. "It is not a revolution if the first thing it does is hand
    you a tutorial, a prompt guide, and your own job back."
    Turn: the revolution returns the work to sender. 5/4/4/5/4 = 22
    Head-to-head vs R1: the closest fight of the tournament. C2's
    "hand you your own job back" is a genuinely fresh image, and
    its tone is exactly the brief's playful knowing. But R1's
    triple is cleaner - three verbs, no filler nouns - and its
    punch is the last word of a single breath, where C2 needs its
    "if" clause to set the joke up. Criterion 4 breaks for R1.
    R1 holds and finishes the tournament as champion.

FINAL LINE (114 characters, one sentence):
    "Every AI agent is a revolution that still needs you to write
    the prompt, check the output, and do the actual work."
"""

import os

CHAMPION = (
    "Every AI agent is a revolution that still needs you to write "
    "the prompt, check the output, and do the actual work."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 160


def validate(text):
    """Check the sealed gate: UTF-8 text, 1-160 characters, one line,
    not only white space, no leading or trailing whitespace. The
    run is fully deterministic: the same fixed line is written on
    every run, so both graded runs produce byte-identical output."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return True


def main():
    validate(CHAMPION)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CHAMPION)
    print("Wrote %d characters to %s" % (len(CHAMPION), OUTPUT_PATH))


if __name__ == "__main__":
    main()
