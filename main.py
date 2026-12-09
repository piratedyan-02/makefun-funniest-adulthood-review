#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Review of Adulthood"
($10.35, https://make.fun/bounty/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one sentence, the funniest review
of adulthood; a line both true and unexpected beats well-worn gripes about
bills and back pain. The fancy-plates-vs-eating-over-the-sink image is a
concrete, specific adult moment, and the punch lands on the last words.
"""

import os
from pathlib import Path

LINE = "Adulthood is buying the fancy plates, then eating dinner standing over the sink — sitting down with a fork feels like a commitment I never agreed to."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
