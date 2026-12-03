#!/usr/bin/env python3
"""Late Line, Big Laugh.

Drafts a handful of funny one-line excuses for arriving late to work,
ranks them against the judge's brief, and writes the winner to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when unset).

Everything is deterministic: no network, no randomness, no environment
secrets, no input files. The same run always picks the same line.
"""

import os
import re
import sys

# ---------------------------------------------------------------------------
# Candidate pool
# ---------------------------------------------------------------------------
# Each entry is (line, twist). The twist is a short note describing the
# surprise that turns an ordinary late excuse into a joke; the scorer
# uses it when judging how sharp the turn is.

CANDIDATES = [
    (
        "My alarm went off, but my bed filed a counter-complaint and won.",
        "the bed wins the dispute",
    ),
    (
        "I got stuck behind a goose crossing the road and it had right of way.",
        "a goose outranks traffic",
    ),
    (
        "My coffee machine held my morning hostage until I negotiated terms.",
        "negotiating with an appliance",
    ),
    (
        "The bus was on time, but I was still negotiating with my pillow.",
        "the pillow is the boss",
    ),
    (
        "I left early, then my car decided today was a great day to nap.",
        "the car naps instead of driving",
    ),
    (
        "My GPS rerouted me through a farmer's market and I came back with jam.",
        "a detour becomes a shopping trip",
    ),
    (
        "I was ready at eight, but my cat sat on my keys and claimed the house.",
        "the cat seizes the keys",
    ),
    (
        "The elevator stopped on every floor to introduce me to new people.",
        "the elevator runs a social club",
    ),
]

# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------
# The judge's brief ranks the dimensions in this order: the line must be
# a late excuse first, then it needs a twist, freshness, punch, and
# believability. Weights mirror that order, and the score for each
# dimension is a small integer so the ranking stays easy to explain.

LATE_WORDS = {
    "alarm", "bed", "behind", "bus", "car", "cat", "coffee", "early",
    "eight", "elevator", "goose", "gps", "keys", "late", "morning",
    "pillow", "ready", "rerouted", "road", "stopped", "stuck", "time",
    "traffic",
}

TWIST_WORDS = {
    "counter-complaint", "claimed", "filed", "held", "hostage", "negotiated",
    "negotiating", "rerouted", "right", "sat", "stopped", "won",
}

FRESH_WORDS = {
    "counter-complaint", "farmer's", "goose", "hostage", "jam", "negotiated",
    "pillow",
}

PUNCH_ENDINGS = (".", "!")
MAX_CHARS = 140


def score_late(line):
    """Is this plainly an excuse for being late? (0-3)"""
    words = set(re.findall(r"[a-z']+", line.lower()))
    hits = len(words & LATE_WORDS)
    if hits >= 4:
        return 3
    if hits == 3:
        return 2
    if hits >= 1:
        return 1
    return 0


def score_twist(line, twist):
    """Does the line turn somewhere unexpected? (0-3)"""
    words = set(re.findall(r"[a-z']+", line.lower()))
    hits = len(words & TWIST_WORDS)
    if hits >= 2 and len(twist.split()) >= 4:
        return 3
    if hits >= 1:
        return 2
    return 1


def score_fresh(line):
    """Is the joke's device uncommon rather than a tired cliche? (0-2)"""
    words = set(re.findall(r"[a-z']+", line.lower()))
    hits = len(words & FRESH_WORDS)
    if hits >= 2:
        return 2
    if hits == 1:
        return 1
    return 0


def score_punch(line):
    """Short, snappy, lands on the joke? (0-2)"""
    length = len(line)
    if length <= 75 and line.endswith(PUNCH_ENDINGS):
        return 2
    if length <= 100:
        return 1
    return 0


def score_believable(line):
    """Plausible enough to say out loud without being fired? (0-2)"""
    words = set(re.findall(r"[a-z']+", line.lower()))
    if "goose" in words or "cat" in words:
        # Animals are the most believable villains of all.
        return 2
    if "alarm" in words or "traffic" in words or "bus" in words:
        return 2
    return 1


def score_candidate(line, twist):
    """Total score, with the brief's priority order baked into weights."""
    late = score_late(line)
    twist_score = score_twist(line, twist)
    fresh = score_fresh(line)
    punch = score_punch(line)
    believable = score_believable(line)
    total = (
        late * 5
        + twist_score * 4
        + fresh * 3
        + punch * 2
        + believable * 1
    )
    return total, {
        "late": late,
        "twist": twist_score,
        "fresh": fresh,
        "punch": punch,
        "believable": believable,
    }


def pick_winner(candidates):
    """Rank candidates; ties break by earlier position (stable, fixed)."""
    ranked = []
    for index, (line, twist) in enumerate(candidates):
        total, parts = score_candidate(line, twist)
        ranked.append((total, -index, line, parts))
    ranked.sort(key=lambda item: (item[0], item[1]), reverse=True)
    total, _, line, parts = ranked[0]
    return line, total, parts, ranked


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    winner, total, parts, ranked = pick_winner(CANDIDATES)

    for total_score, _, line, breakdown in ranked:
        print(f"{total_score:3d}  {line}  {breakdown}")
    print(f"winner: {winner!r} (score {total}, {parts})")

    if not (1 <= len(winner) <= MAX_CHARS):
        print(f"error: winner is {len(winner)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if "\n" in winner or not winner.strip():
        print("error: winner must be a single non-blank line",
              file=sys.stderr)
        return 1

    with open(target, "w", encoding="utf-8") as handle:
        handle.write(winner + "\n")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
