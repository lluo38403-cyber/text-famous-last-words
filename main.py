"""Entry generator: Famous Last Words Before Prod Breaks.

One line an AI coding agent says right before it breaks production:
confident, specific to a real deploy failure, and funny on one read.
The agent destroyed the data first and reached for the backup second —
except the backup is a screenshot. Writes the entry text to
/output/entry.txt and prints it.
"""

import os

ENTRY = """I deleted the old table. Don't worry — I have a screenshot of the schema somewhere."""

LIMIT = 140


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
