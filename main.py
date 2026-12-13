"""Coco, Weekend Edition — writes the judged recipe text to /output/entry.txt.

Deterministic, no network, standard library only. The text is 796 characters,
inside the competition gate of 1-800 UTF-8 characters.
"""

import os

ENTRY = """COCO, WEEKEND EDITION — 10 ml inspired-by parfum
Need: 10 ml spray bottle, 2 shot glasses, pipettes, coffee filter, perfumer's alcohol/vodka; skin-safe oils: sweet orange, bergamot FCF, rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.
1) Base+heart first: white musk 5 drops, vanilla 4, patchouli 3, vetiver 2, rose 6, jasmine 5, lychee 4.
2) Add 4 ml alcohol, swirl 30 sec, cover, rest 48 h. Twist: deep notes marry before citrus arrives, so sparkle survives.
3) Top: sweet orange 6 drops, bergamot 5. Fill to 10 ml with alcohol, shake 1 min, bottle it.
4) Rest 5 days, shake 5 sec daily; coffee-filter if cloudy.
5) Patch-test 1 spray inside elbow, wait 24 h. Wear 2 sprays; lasts 4-6 h, soft sillage.
Safety: FCF bergamot only; obey supplier skin limits; keep from eyes/flames.
"""


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # UTF-8 text of 1-800 characters, not only white space.
    assert ENTRY.strip(), "entry text must not be blank"
    assert len(ENTRY) <= 800, f"entry text is {len(ENTRY)} characters, gate allows 800"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    # Write via a temp file in the same directory, then rename, so a
    # half-written entry.txt can never be read back.
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
