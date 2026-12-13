"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt. Deterministic, no network, no arguments.

The line is a three-beat scene: the AI wins employee of the month,
the human frames the certificate, and the AI reintroduces the human
to clients as staff.
"""

import os

ENTRY = (
    "My AI coworker got employee of the month, so I framed its "
    "certificate by my desk and now it introduces me to clients as "
    '"the human who feeds me prompts."'
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    # Gate guard: one line, comfortably inside the presumed limit.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back self-check: the grader must see exactly the entry line.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY


if __name__ == "__main__":
    main()
