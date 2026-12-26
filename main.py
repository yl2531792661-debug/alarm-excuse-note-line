"""Your Alarm Clock Writes Your Excuse Note (one funny line in the clock's voice).

Angles drafted:
1. Dear boss, I rang twice, snoozed once, and watched him negotiate like a hostage — at some point a clock has to respect the deal.
2. He set me for 7:00, argued me down to 7:40, and I am only the messenger with bells.
3. I did my job at full volume; the snooze button did his.

Winner: angle 1. The excuse-note framing, the rang-twice/snoozed-once evidence, and the hostage-negotiation image give the clock a real voice.
"""

import os
from pathlib import Path

# Final line; rang twice, snoozed once is the clock's evidence.
ENTRY = 'Dear boss, I rang twice, snoozed once, and watched him negotiate like a hostage — at some point a clock has to respect the deal.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    # Revised after running it: the note must stay in the clock's voice.
    assert ENTRY.startswith("Dear boss, I rang"), "entry must be the clock's note"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
