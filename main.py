"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, as spoken by a CAPTCHA challenge to the human trying
to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    # The CAPTCHA already knows the answer; its only joy is watching
    # the human guess. Fake politeness ("Please select...") + suspicion
    # ("We already know") + a tiny bit of power ("enjoy watching").
    "Please select all squares containing a traffic light. "
    "We already know which ones. "
    "We just enjoy watching you guess."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
