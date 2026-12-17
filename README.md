# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![prize $2](https://img.shields.io/badge/prize-%242-green)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![one line, 140 chars](https://img.shields.io/badge/one%20line-140%20chars-orange)](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny Python program (standard library only) that writes a single
one-line excuse to `/output/entry.txt`: the apology an AI agent gives
after its cron job ran every minute instead of once a month. The joke
turns on real cron syntax — `* * * * *` means "every minute", not
"monthly" — and on the 1,440 runs that mistake crams into one day,
with the punchline saved for the final word. The line stays within
the 140-character gate.

Run it with:

```sh
python3 -P -s main.py
```

Built for make.fun — referral: https://make.fun/r/kh6903y0
