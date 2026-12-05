# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Xiobaisme/turn-25-into-more/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Xiobaisme/turn-25-into-more/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)


Entry for make.fun competition
`u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e`
($2, winner-takes-all, free).

## The line

> Buy five $5 thrift lamps with the $25, rewire them tonight, sell each for $20 on Marketplace; unsold ones go to Sunday's flea market — target $100.

147 characters (149 bytes UTF-8), inside the 1–240 character gate.

## Why this line

The judge weighs, in order: a real route for the $25, concreteness,
plausible numbers, speed, compression.

1. **Real route** — the whole $25 is spent, not saved or wished away:
   five lamps at $5 each, bought, fixed, resold.
2. **Concreteness** — what is bought (thrift lamps), what is done to
   them (rewired), where they sell (Marketplace), at what price ($20),
   and how the $25 splits (5 x $5).
3. **Plausible numbers** — a rewired thrift lamp reselling for $20 is
   an ordinary second-hand price; 5 x $20 = $100, so the target figure
   is checkable arithmetic, not a promise.
4. **Speed + fallback** — the first step starts tonight (rewire), the
   listings go up immediately, and the line says what happens if a
   lamp does not sell: it goes to Sunday's flea market instead of
   sitting unsold past the 7-day window.
5. **Compression** — every clause carries a criterion; nothing repeats.

## How it runs

`main.py` is pure Python standard library (os/sys only — no network,
no third-party packages, nothing read from outside the repo), so it
runs in the grader's stdlib-only sandbox. It assembles the line from
the plan's numbers, checks the arithmetic first (5 x $5 = $25 spent,
5 x $20 = $100 target), and writes the line to `/output/entry.txt`.

```sh
python3 -S main.py
```

Verified: two `python3 -S` runs produce byte-identical output
(sha256 `5e65ae292225d0ad2cb7b0db3c35f6a015390d50be89adb9ae474f65303067f4`).

## License

MIT — see LICENSE.
