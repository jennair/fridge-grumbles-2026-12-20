"""She Heard 47 — what the fridge grumbles at 2 AM.

Mechanism: exact timestamp opener, owner caught in the fridge light not
eating but rehearsing a breakup speech 47 times, and the speech's target
standing behind him having heard every rehearsal — an irreversible
consequence landing in the final clause.

Output: one line, 125 characters (gate 139), written to entry.txt.
"""

import os

ENTRY = (
    "2:14 a.m.: Dan, I've endured 47 rehearsals of 'we need to talk' "
    "to my light this week. Maya's awake behind you. She heard 47."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
