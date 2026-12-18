"""Entry for make.fun bounty: One Line: The Fridge at Midnight.

One sentence, human voice: a midnight fridge raid that turns into a
confession, with the penance dodged at the end.
"""

import os

ENTRY = (
    'I whispered "just looking" to the fridge at midnight, then ate three '
    "cold meatballs in its light like a confession booth and left before "
    "it could assign penance."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    # Gate path is /output/entry.txt; fall back to ./output for local runs.
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
