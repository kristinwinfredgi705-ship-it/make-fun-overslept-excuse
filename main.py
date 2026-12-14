"""Write one oversleeping excuse to the make.fun output path.

The entry is a single fixed line: no network, no randomness, and no
input files, so every run produces exactly the same text.
"""

import os

# The excuse itself, revised for a fresher turn than the first draft's
# dream promotion: five alarms become five meetings, the dream self
# dutifully attends and takes minutes (the pun carries the delay),
# and the punch lands on the one job it forgot -- waking the sleeper.
# Concrete numbers, one reading, well inside the 120-character limit.
EXCUSE = (
    "Five alarms went off; my dream self attended every meeting, "
    "took minutes, and adjourned without waking me."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 120


def check_excuse(text):
    """Refuse to ship a line the gate would reject."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must have no stray whitespace")
    if not text.endswith("."):
        raise ValueError("excuse must land as one finished sentence")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            "excuse is %d characters; limit is %d"
            % (len(text), MAX_CHARACTERS)
        )
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Create the output directory if needed, then write the line."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main():
    line = check_excuse(EXCUSE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
