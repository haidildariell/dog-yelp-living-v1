"""Your Dog's One-Line Yelp Review of Living With You.

Writes one Yelp-style review, in the dog's voice, to entry.txt.
The household: Milo, age two, rules from his high chair; his mother
runs air defence over the tribute. The dog reviews the monarchy.
"""

import os

RATING = "★★☆☆☆"
HOUSEHOLD = "Milo, age two, drops tribute from his high chair like a tiny king"
COMPLAINT = "his mother intercepts it mid-air"
VERDICT = "so I review the monarchy, not the menu."


def review_text():
    # Yelp shape: rating first, then the household, the complaint,
    # and the verdict the dog can actually defend.
    beats = [HOUSEHOLD + ";", COMPLAINT + ",", VERDICT]
    return RATING + " " + " ".join(beats)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    text = review_text()
    assert 1 <= len(text) <= 199
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
