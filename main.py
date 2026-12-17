#!/usr/bin/env python3
"""Write a three-word production outage alert to /output/entry.txt.

The alert is exactly three words, followed by a brief parenthetical
reason that implicates the alert itself in the outage it reports.
"""

import os

ALERT_WORDS = ("Logs", "Filled", "Disk")
REASON = "including this alert"


def compose_alert() -> str:
    """Compose the alert and assert it matches the required form."""
    assert len(ALERT_WORDS) == 3, "alert must be exactly three words"
    assert all(word.isalpha() for word in ALERT_WORDS)
    line = f"{' '.join(ALERT_WORDS)} ({REASON})"
    head, _, tail = line.partition(" (")
    assert len(head.split()) == 3
    assert tail.endswith(")") and "\n" not in line
    assert 1 <= len(line) <= 140
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(compose_alert() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
