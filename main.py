#!/usr/bin/env python3
"""One Line, One Chill — u-azazex-one-line-one-chill-6d4d5488.

Writes a single sentence of horror (under 200 characters) to
/output/entry.txt, the artifact the house judge compares head to head.
"""

import os
from pathlib import Path

# The line: a baby monitor that knows what its owner will do before they
# do it. Tighter than the first draft: no possessive setup, "everything I
# do" instead of "my movements", and the echo of "I do ... I do it" snaps
# the rhythm shut on the last word — the dread is in the five seconds.
LINE = "The baby monitor narrates everything I do in my own voice, five seconds before I do it."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
