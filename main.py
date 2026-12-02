#!/usr/bin/env python3
"""Late Line, Big Laugh -- make.fun entry.

Writes one short, funny excuse for being late to work to entry.txt.

The program holds a small pool of candidate one-liners it drafted, scores
each against the judge's brief (on-subject late excuse first, then twist,
freshness, punch, believability), and writes the winner. Deterministic:
no network, no randomness, no environment secrets, no input files.
Run:  python3 main.py [output_path]   (default: $MAKEFUN_OUTPUT_DIR/entry.txt
      or /output/entry.txt when that variable is unset)
Gate: /output/entry.txt must be UTF-8 text, 1-140 chars, not blank.
"""

import os
import sys
from pathlib import Path

# Weights follow the judge's brief, most important first.
WEIGHTS = {
    "on_subject": 3,   # a late-for-work excuse, not a general workplace joke
    "twist": 3,        # sharper, funnier twist landing inside the line
    "freshness": 2,    # fresh and surprising, not a stock excuse
    "punch": 1,        # short, tight, easy to get in one read
    "believable": 1,   # straight-faced; a boss might actually hear it
}

# Scores are 0-5, judged by hand against the brief above.
CANDIDATES = [
    {
        "text": "Sorry I'm late \u2014 a goose blocked the office car park "
                "entrance and I respect the chain of command.",
        # Explicit late excuse; the twist is treating a goose as a superior
        # officer. Fresh image, no stock phrasing, one tight sentence.
        "on_subject": 5, "twist": 5, "freshness": 5, "punch": 4,
        "believable": 4,
    },
    {
        "text": "The train was on time. I was not on the train. "
                "We have agreed to disagree.",
        # Dry and punchy, but "missed the train" is a stock excuse at heart.
        "on_subject": 4, "twist": 4, "freshness": 3, "punch": 5,
        "believable": 3,
    },
    {
        "text": "My neighbour's parrot learned my alarm sound and has "
                "been cancelling it.",
        # Fresh and surprising; the joke is one-note and a boss may doubt it.
        "on_subject": 4, "twist": 4, "freshness": 4, "punch": 4,
        "believable": 3,
    },
    {
        "text": "My phone updated overnight and reset my alarm to a "
                "timezone I don't live in.",
        # Relatable and believable, but alarm excuses are stock-adjacent.
        "on_subject": 4, "twist": 3, "freshness": 3, "punch": 4,
        "believable": 5,
    },
    {
        "text": "I followed my satnav's shortcut into a field this "
                "morning. It was very scenic.",
        # Funny image, but it never actually says it made me late.
        "on_subject": 3, "twist": 3, "freshness": 3, "punch": 4,
        "believable": 4,
    },
    {
        "text": "Sorry I'm late, traffic was terrible.",
        # Control: the stock excuse. On subject and believable, no twist.
        "on_subject": 5, "twist": 1, "freshness": 1, "punch": 3,
        "believable": 5,
    },
]


def score(candidate):
    """Weighted score plus a per-criterion breakdown for the log."""
    total = 0
    breakdown = {}
    for key, weight in WEIGHTS.items():
        part = candidate[key] * weight
        breakdown[key] = part
        total += part
    return total, breakdown


def gate_ok(text):
    """The sealed gate only: UTF-8, 1-140 chars, not only whitespace, one line.

    On-subjectness ("does it read as a late excuse?") is NOT a hard filter
    here: the judge already knows every entry is a late excuse, so lines
    like the train one are legitimate excuses even without the word "late".
    That judgement lives in each candidate's hand-scored on_subject mark,
    where the ranking can weigh it instead of the filter killing 4 of 6
    candidates before scoring starts (first run showed exactly that).
    """
    if not text or not text.strip():
        return False, "empty or whitespace-only"
    if text != text.strip():
        return False, "leading or trailing whitespace (would ship unseen)"
    if len(text) > 140:
        return False, f"{len(text)} chars, over the 140 cap"
    if "\n" in text.strip() or "\r" in text:
        return False, "more than one line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "not UTF-8"
    return True, ""


def pick():
    """Filter by the gate, then take the highest score (shorter wins ties)."""
    ranked = []
    for cand in CANDIDATES:
        ok, why = gate_ok(cand["text"])
        if not ok:
            print(f"reject: {why}: {cand['text']!r}", file=sys.stderr)
            continue
        total, breakdown = score(cand)
        ranked.append((total, len(cand["text"]), cand, breakdown))
    if not ranked:
        raise SystemExit("no candidate passed the gate")
    ranked.sort(key=lambda row: (-row[0], row[1]))
    total, _length, winner, breakdown = ranked[0]
    return winner, total, breakdown, ranked


def default_output_path():
    """Grader output dir when set, else the RULES.txt path /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv):
    out_path = Path(argv[1]) if len(argv) > 1 else default_output_path()
    winner, total, breakdown, ranked = pick()
    text = winner["text"]
    for total_i, _length, cand, _bd in ranked:
        print(f"  {total_i:2d} chars={len(cand['text']):3d}  {cand['text']}")
    print(f"winner score={total} breakdown={breakdown}")
    print(f"winner chars={len(text)} bytes={len(text.encode('utf-8'))}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))  # no trailing newline: exact line
    back = out_path.read_text(encoding="utf-8")
    ok, why = gate_ok(back)
    if not ok or back != text:
        raise SystemExit(f"verify failed after write: {why}")
    print(f"wrote {out_path}: {text}")


if __name__ == "__main__":
    main(sys.argv)
