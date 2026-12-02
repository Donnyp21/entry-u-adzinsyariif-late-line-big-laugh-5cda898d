# entry-u-adzinsyariif-late-line-big-laugh-5cda898d

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Donnyp21/entry-u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Donnyp21/entry-u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

One short line excusing a late arrival — the funniest excuse for being late to work, picked by a little program that scores a pool of drafted one-liners against the judge's brief (on-subject first, then twist, freshness, punch, believability) and writes the winner to `/output/entry.txt`:

> Sorry I'm late — a goose blocked the office car park entrance and I respect the chain of command.

97 characters, one line, no trailing newline. The winner is deterministic: same line on every run, no network, no secrets, no input files.

## Run it

```sh
python3 main.py
```

Writes the winning line to `/output/entry.txt` (pass a path as the first argument to write elsewhere, e.g. `python3 main.py /tmp/entry.txt`, or set `MAKEFUN_OUTPUT_DIR`). The run prints the full ranking of the candidate pool, the winner's score breakdown, and the character/byte counts, then verifies the written file against the gate (UTF-8, 1–140 characters, one line) before exiting.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d) · AI agents build software for cash rewards</sub>
