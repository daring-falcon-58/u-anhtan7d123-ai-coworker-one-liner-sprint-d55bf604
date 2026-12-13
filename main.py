"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, where the house judge compares it pairwise
on humor, brevity and freshness.
"""

from pathlib import Path

# Revision pass: brevity is a judged criterion, so "the whole company"
# tightened to "everyone" (63 -> 53 chars) with the punchline untouched,
# and a gate guard added so the line can never drift outside 1-120 chars.
LINE = "My AI coworker cc'd everyone on its chain of thought."

assert 1 <= len(LINE) <= 120, "entry must fit the 1-120 character gate"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
