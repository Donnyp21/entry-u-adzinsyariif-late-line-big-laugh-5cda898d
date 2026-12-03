# Late Line, Big Laugh

A small deterministic Python program that drafts several funny one-line
excuses for being late to work, scores each one against the judge's
brief, and writes the winning line to `entry.txt`.

## How it works

1. Eight candidate excuses are drafted in `main.py`, each paired with a
   short note on its twist.
2. Every candidate is scored on five dimensions, in the brief's priority
   order: being a late excuse first, then twist, freshness, punch, and
   believability. Scores come from small keyword checks and length
   rules, weighted so the late-excuse dimension matters most.
3. The highest-scoring line wins; ties break by the candidate's earlier
   position, so the result is fully deterministic.
4. The winner is written to `$MAKEFUN_OUTPUT_DIR/entry.txt`
   (`/output/entry.txt` when the variable is unset), after a gate check
   that it is a single non-blank line of 1–140 characters.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-late-line python3 main.py
cat /tmp/out-late-line/entry.txt
```

No network, no randomness, no input files — the same run always picks
the same line.
