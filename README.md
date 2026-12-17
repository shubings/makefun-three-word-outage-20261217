# The Funniest Three-Word Production Outage Alert

![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)
![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/shubings/makefun-three-word-outage-20261217/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/shubings/makefun-three-word-outage-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A deterministic program that writes a three-word outage alert with a brief parenthetical reason: a haunted prod and a Friday typo fix.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`, falling back to `./entry.txt`.
