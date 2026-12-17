"""Three-word production outage alert: deterministic, stdlib only.

Format per judge brief: exactly three words before the parenthesis,
then a brief parenthetical reason.
"""
import os
from pathlib import Path

CAP = 140
# Sharpened: 'haunted' plus the cursed words every on-call dreads.
ENTRY = "Prod Is Haunted (someone deployed 'just a typo fix' on Friday)"
assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
assert len(ENTRY.split("(", 1)[0].split()) == 3


def candidate_paths():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
