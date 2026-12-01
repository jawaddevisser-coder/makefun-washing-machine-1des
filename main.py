"""The Funniest Thing Your Washing Machine Would Say — entry program.

Writes one first-person line, in the washing machine's own voice, to
/output/entry.txt. The line is fixed: the joke is the artifact, so the
program is deterministic and has no input, no network and no randomness.
"""

import os

LINE = (
    "My whole world is one small round window, and all I ever see through it "
    "is you, watching me spin like I'm television."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
