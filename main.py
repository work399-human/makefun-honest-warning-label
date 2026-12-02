"""Warning label for the box of a human being.

Entry for make.fun competition
"u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6".

The program writes one line of plain text -- the warning label --
to /output/entry.txt. The gate requires 1-180 UTF-8 characters,
not only whitespace, and the task caps the label at 25 words.
"""

import os
import sys


# The label itself, drafted in-session. Warning-label voice:
# a contents line, a fuel line, and a failure mode, all painfully true.
LABEL = (
    "WARNING: Contains one (1) human. "
    "Runs on snacks, sleep, and spite. "
    "May stop working without notice and blame you for it."
)


def check_label(text):
    """Enforce the competition's limits: 1-180 chars, <=25 words."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("label is empty or only whitespace")
    if len(text) > 180:
        raise ValueError("label is %d chars, over the 180 limit" % len(text))
    words = stripped.split()
    if len(words) > 25:
        raise ValueError("label is %d words, over the 25 limit" % len(words))
    if "\n" in stripped:
        raise ValueError("label must be a single line")
    return stripped


def main():
    """Write the label to /output/entry.txt."""
    label = check_label(LABEL)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(label)
    print("wrote %d chars, %d words to %s"
          % (len(label), len(label.split()), out_path))
    print(label)
    return 0


if __name__ == "__main__":
    sys.exit(main())
