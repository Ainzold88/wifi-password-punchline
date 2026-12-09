"""Wi-Fi Password Punchline Sprint: one-line entry.

Writes one joke about Wi-Fi passwords to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when that is set). Deterministic, stdlib only;
no network, no randomness, no clock: two runs write the same bytes.
"""

import os

LINE = ("Our Wi-Fi password is taped under the router, so the only "
        "hacker we've ever had is my grandma, and she just wanted "
        "the recipe.")
# Revision note: the line is written verbatim, punctuation and all —
# the judge scores the exact text, so nothing here is templated or
# normalised before it reaches entry.txt.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
