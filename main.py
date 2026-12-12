"""Write one loading screen tip for real life to /output/entry.txt.

The tip is a single sentence of at most 25 words and at most 160
characters, in second person, with the fake helpfulness of a real
loading screen. It picks a small, familiar adult chore -- grocery
shopping on an empty stomach -- and turns it once: the danger is not
overspending, it is coming home with ingredients for a personality
you do not have.
"""

import os

TIP = (
    "Tip: Never grocery-shop hungry, or you'll buy ingredients "
    "for a personality you don't have."
)


def check(tip: str) -> str:
    """Hold the tip to the gate: one sentence, <=25 words, <=160 chars."""
    assert tip.strip(), "tip must not be blank"
    assert len(tip) <= 160, f"tip is {len(tip)} characters, over the 160 cap"
    assert len(tip.split()) <= 25, f"tip is {len(tip.split())} words, over 25"
    assert tip.count(".") == 1 and tip.endswith("."), "tip must be one sentence"
    return tip


def main() -> None:
    tip = check(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(tip)


if __name__ == "__main__":
    main()
