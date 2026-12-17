"""Three-Word Production Outage Alert.

Brainstorming notes for this entry, from the judge brief:
- The form is strict: exactly three words, then a brief
  parenthetical reason, one line, at most 140 characters.
- Stock angles were rejected first: a Friday deploy, a screaming
  pager, DNS did it, and it worked on staging are all jokes the
  field will submit by the hundreds, so they read as cliches.
- The fresher angle is recursion. Every engineer fears the deploy
  that breaks prod, but the deeper dread is the rollback itself
  becoming the incident, because then the escape hatch is on fire.
- So the alert states that loop plainly, and the parenthetical
  twists the knife: even the undo managed to undo itself.
- Both halves carry a joke, neither half explains the other,
  and the whole line is short enough to paste into an incident
  channel the second the pager goes off.
"""

import os

# One literal, so the three-word form and the character cap can
# be audited at a glance against the rules in the kit.
ALERT = "Rollback Needs Rollback (the undo undid itself)"


def check_form(text: str) -> None:
    # Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
    assert text.strip(), "alert must not be only whitespace"
    assert 1 <= len(text) <= 140, f"character count {len(text)}"
    # Judge form: exactly three words before the parenthesis.
    head, sep, tail = text.partition(" (")
    assert sep, "alert needs a parenthetical reason"
    assert len(head.split()) == 3, f"words before parenthesis: {head!r}"
    assert tail.endswith(")"), "parenthetical must close the line"
    # The reason stays brief: a handful of words, no second setup,
    # because extra explanation never helps a punchline land.
    reason = tail[:-1]
    assert 1 <= len(reason.split()) <= 6, f"reason words: {reason!r}"
    assert "(" not in reason and ")" not in reason
    assert "\n" not in text, "alert must stay on one line"


def main() -> None:
    check_form(ALERT)
    # The grader reads /output/entry.txt; a fresh sandbox may not
    # have that folder yet, so create it before writing.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT)


if __name__ == "__main__":
    main()
