# The 90/10 Confession

![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/shubings/makefun-honest-excuse-20261215/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/shubings/makefun-honest-excuse-20261215/reward.svg)

Competition: [The Honest Excuse on make.fun](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

A make.fun entry: one honest, funny excuse for missing a deadline.
No traffic, no dog, no mysteriously dead laptop — just the confession
every project eventually earns: the easy 90% got polished first, the
last 10% turned out to be the actual job, and embarrassment did the
rest. It is finished now. Just late.

## Run

```bash
python3 main.py
```

This writes the entry to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
when that variable is set, otherwise `/output/entry.txt`, and if
that directory is not writable, `./entry.txt` in the working
directory. The output is deterministic: two runs produce identical
bytes. The entry is 209 characters, inside the 280-character cap.

## Files

- `main.py` — the entry writer, standard library only.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry wallet claim file.
