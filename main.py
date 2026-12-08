"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one compact, repeatable formula (<=280 chars) to /output/entry.txt.
Stdlib only, no network, no secrets, no reads outside the repo.
"""

import os

ENTRY = (
    "0-2s: alarm 06:00 closeup, 'My AI earned while I slept.' "
    "Loop: how much? Caps: word-by-word Anton 72pt low 3rd, "
    "yellow $/verbs. 2-9 02:00/03:30/05:00, 10-16 fail, 17-24 $ now, "
    "25-30 'Again tomorrow?' Tools: GPT-4o, 11Labs Adam, CapCut "
    "9:16 30fps. Series: same alarm/yellow/loop"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
