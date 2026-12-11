#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe ($2 one-liner).

Writes an original inspired-by DIY home perfume recipe to
output/entry.txt (UTF-8, 1-1000 characters, kit gate).

Design (v5, main-session rewrite, second pass): the five blocks live
in one ordered table of (label, paragraph) pairs; a plain loop builds
the entry, a boolean gate check guards the length, and the file is
written in text mode with newline="" so no trailing newline can sneak
in. No classes, no dataclasses, no generators -- deliberately the
opposite shape from the v4 pass in this same session.

The recipe wording is frozen contest content. Only the code around it
changed; the rendered entry must stay byte-identical.
"""

import sys
from pathlib import Path

# The entry as (label, paragraph) pairs, in file order. The wording is
# frozen: joined with a blank line, these five paragraphs are the entry.
TABLE = (
    ("title", "Baccarat Rouge 540 -- Home-Inspired Eau de Parfum (10 mL)"),
    (
        "concentrate",
        "Concentrate, 40 drops (about 2 mL):\n"
        "Amberwood accord 14 drops; ambroxan 10% 10 drops; "
        "jasmine absolute 10% 6 drops; ethyl maltol 10% 6 drops; "
        "saffron infusion 10% 4 drops.",
    ),
    (
        "method",
        "Make it: add the drops to a 10 mL amber glass bottle, then top up "
        "with 8 mL perfumer's alcohol. That is 20% fragrance, 80% alcohol. "
        "Cap and shake gently.",
    ),
    (
        "resting",
        "Macerate: store dark and cool for 4 weeks, shaking twice a week. "
        "Filter through a coffee filter if cloudy.",
    ),
    (
        "usage",
        "Use: test on a blotter, wait 30 minutes, then spray 1-2 times on "
        "skin. Patch-test first; never apply the undiluted concentrate. "
        "Store dark, use within 12 months. The scent deepens over the "
        "first month.",
    ),
)

SEPARATOR = "\n\n"  # one blank line between paragraphs
GATE = (1, 1000)  # kit gate: entry length in characters, inclusive


def build_entry(table):
    """Join the table's paragraphs into the entry, in order."""
    paragraphs = []
    for _label, paragraph in table:
        paragraphs.append(paragraph)
    return SEPARATOR.join(paragraphs)


def passes_gate(text):
    """True when the entry length sits inside the kit gate."""
    low, high = GATE
    return low <= len(text) <= high


def describe(text):
    """One-line summary of the entry, for the run log."""
    return "%d characters, %d paragraphs" % (len(text), len(TABLE))


def emit(text):
    """Write the entry to output/entry.txt with no trailing newline."""
    if not passes_gate(text):
        print(
            "error: entry is %d characters, outside the %d-%d gate"
            % (len(text), GATE[0], GATE[1]),
            file=sys.stderr,
        )
        return None
    destination = Path(__file__).resolve().parent / "output" / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return destination


def main():
    entry = build_entry(TABLE)
    destination = emit(entry)
    if destination is None:
        raise SystemExit(1)
    print("Wrote %s (%s)" % (destination, describe(entry)))


if __name__ == "__main__":
    main()
