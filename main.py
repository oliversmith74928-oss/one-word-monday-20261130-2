"""One Word Monday: a single word that sums up Monday.

The chosen word is "Reboot": Monday is the cold restart after the
weekend shuts everything down -- the alarm, the inbox and the to-do
list all coming back online at once, whether you are ready or not.
One word, no explanation needed.

Standard library only. The program writes the word to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

WORD = "Reboot"


def validate_entry(text):
    """Check the entry against the bounty gate before writing it out."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 16:
        raise ValueError("entry must be 1-16 characters, got %d" % len(text))
    if len(text.split()) != 1:
        raise ValueError("entry must be a single word")
    if not text.isalpha():
        raise ValueError("entry must be a single plain word, no punctuation")
    return text


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    word = validate_entry(WORD)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(word)


if __name__ == "__main__":
    main()
