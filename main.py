"""Write the sick-day excuse one-liner to /output/entry.txt.

Entry for the make.fun competition "One Line: The Funniest Excuse
for Calling in Sick": one line, at most 160 characters, judged
two at a time against other excuses.
"""

import os

# The excuse, 131 characters. Setup: a sneeze so violent the
# smartwatch's crash detection fires. Twist: the watch asks if he
# has been in a car crash. Second turn: he now trusts the watch's
# diagnosis over his own, which is why he is staying home.
LINE = (
    "Sorry, I can't come in \u2014 I sneezed so hard my smartwatch "
    "asked if I'd been in a car crash, and now I trust its "
    "diagnosis over mine."
)


def validate(line: str) -> None:
    """Self-test the line against the gate before writing it.

    Mirrors the kit RULES.txt gate (/output/entry.txt is UTF-8
    text of 1 to 160 characters, not only white space) and adds
    the form checks the judge rewards: exactly one line, clean
    spacing, and a finished sentence.
    """
    assert line.strip(), "entry must not be only white space"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert len(line) == 131, "entry length drifted from the tested line"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must have no edge white space"
    assert "  " not in line, "entry must have single spacing"
    assert line.endswith("."), "entry must end as a finished sentence"
    assert line.encode("utf-8").decode("utf-8") == line, "entry must be UTF-8"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
