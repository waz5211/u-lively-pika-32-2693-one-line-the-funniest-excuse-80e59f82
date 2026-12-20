#!/usr/bin/env python3
"""Write a one-line sick-call excuse to /output/entry.txt.

Why the line works: it opens as an ordinary sick call, then escalates one
mundane symptom (a sneeze) into an absurd overreaction from a smartwatch,
landing the punchline on the final phrase. The image is instant, the
premise is unmistakably a sick excuse, and it stays well under 160 chars.
"""

import os

LINE = (
    "I'm calling in sick — I sneezed so hard my smartwatch asked if I'd "
    "been in a car crash and started dialing emergency services."
)


def main() -> None:
    # Robustness: guarantee the entry is a single, non-empty line that
    # fits the 160-character limit before it is ever written out.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} out of 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
