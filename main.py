"""The 3 a.m. outage status page, one calm funny line.

Status-page voice at its best: a timestamp, a gentle euphemism
for the outage, reassurance about the data, and a human detail
(the coffee) as the turn. Inside the 140-character cap.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "03:00 — Some services are napping without permission. We're "
    "waking them gently; your data is safe and the coffee's already on."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
