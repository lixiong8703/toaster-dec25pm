"""One-line toaster excuse, at most 160 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-160 characters, single line, English,
first-person toaster voice with the crumb-tray grudge and the
punchline in the back half.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 160  # gate limit from kit/RULES.txt


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    # Punchline must land in the back half, per the judge brief.
    assert line.index("cremated with its ancestors") > len(line) // 2
    for required in ("my crumb tray in three years", "your toast"):
        assert required in line, required
    # First-person toaster voice and the burnt-toast subject, explicit:
    # the excuse must own the crumb tray and name the burning.
    assert line.startswith("You haven't emptied my "), line
    assert "burn" in line and "cremated" in line
    # One speakable sentence: no title, no second sentence, no padding.
    assert line.count(".") == 1 and line.endswith(".")
    assert 15 <= len(line.split()) <= 30, len(line.split())


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
