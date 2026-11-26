"""Thankful-judge entry: a quiet thank-you for the reader's careful pause.

Writes one fixed English thank-you note (312 characters) to the
grader-visible output file. Stdlib only, no network, deterministic:
the same bytes are produced on every run.
"""
import os

# The entry text itself. Keep it byte-for-byte: the judge scores this
# exact wording, so any change here changes the entry, not just the code.
TEXT = (
    "The room went quiet a long time ago, and still you read \u2014 "
    "line after line, slow as dusk settling over the floor. "
    "Midway, you stopped. You went back to one small word, "
    "just to be sure you had it right. "
    "Thank you for that pause. "
    "Long after the page is closed, it stays: a lamp left on in an empty room, still warm."
)

OUTPUT_PATH = "/output/entry.txt"

def main():
    # Create the parent directory (not just the fixed /output) so the
    # entry still lands correctly if the output path ever moves.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
