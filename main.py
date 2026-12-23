"""Write the washing machine's one-line excuse for eating one sock.

The brief asks for a single line of English, 160 characters or fewer,
in the machine's own first-person voice, with a petty, specific grudge
and the punchline saved for the back half. The line below blames the
owner's habit of leaving wet laundry sitting for hours, names the exact
sock that was kept, and lands its turn on the final word.

Entrypoint: ``python3 -P -s main.py`` validates the single line
(no embedded newline, 1-160 characters) and writes it, plus a
trailing newline, to ``/output/entry.txt`` for the gate to read.
"""

import os

LINE = (
    "You left me full of wet laundry for nine hours again, so I kept "
    "your left running sock — the neon-heel one. Now we both know "
    "how abandonment smells."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
