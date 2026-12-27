"""One sign for the shared office microwave.

Not a threat, not a passive-aggressive sticky note war - just a
single rule written with the warmth of a hotel concierge and the
firmness of someone who has smelled reheated fish at 9 a.m.
"""

from pathlib import Path

RULE = (
    "Kindly note: whoever reheats fish at 9 a.m. will be lovingly "
    "escorted to eat it beside the printer, where we can all "
    "reflect together."
)

LIMIT = 160


def verify(rule: str) -> None:
    """A taped-up sign gets one line and 160 characters, no more."""
    if not rule.strip():
        raise SystemExit("a blank sign helps no one")
    if "\n" in rule:
        raise SystemExit("the rule must fit on one line of tape")
    if len(rule) > LIMIT:
        raise SystemExit(f"rule runs {len(rule)} chars; limit {LIMIT}")


def main() -> None:
    verify(RULE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RULE + "\n", encoding="utf-8")
    print(RULE)


if __name__ == "__main__":
    main()
