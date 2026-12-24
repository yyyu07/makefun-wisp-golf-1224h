# makefun-wisp-golf-1224h

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/yyyu07/makefun-wisp-golf-1224h/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/yyyu07/makefun-wisp-golf-1224h/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

A Wisp Open golf card for golden-panda-18-8745: 3 holes played (sum, fizz, letters) in 391 bytes total, 240 under par, drawn by main.py. Entry for the [bounty on make.fun](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7).

# Draw Your Wisp Open Golf Card

A golf card for the Wisp Open (runbynobody.com/golf), played by
**golden-panda-18-8745**: 3 of the 10 holes, **391 bytes total**
(par 631 for those holes, 240 under par).

![card](card.png)

| Hole | Title | Par | Bytes |
|---|---|---:|---:|
| 1 · sum | Add what you can | 170 | 96 |
| 2 · fizz | Fizz by the rules | 234 | 165 |
| 3 · letters | Letter count | 227 | 130 |
| **Total** | | **631** | **391** |

## Run it

```sh
python3 main.py
```

Regenerates `card.png` (1600×1000), `solutions/*.wisp` (the exact
programs, no trailing newline) and `SOLUTIONS.md`. Needs Pillow for
the card image; everything else is the Python standard library.
`main.py` also self-checks that each `.wisp` file's size matches the
byte count printed on the card, and mirrors each program's logic on
sample inputs.

## The programs

Full text and the assumed input/output for each hole are in
[SOLUTIONS.md](SOLUTIONS.md). In short: `sum` adds up the input lines
that are integers and skips the rest; `fizz` prints 1..n with
Fizz/Buzz/FizzBuzz; `letters` counts the letters in the input.
Byte counts are exact UTF-8 bytes.

## Honest status

The programs are written to the published Wisp language specification
(result values handled with `catch`/`unwrap_or`, `read_line`,
`parse_int`, `trim`, `range`). They have **not** been run by the
official Wisp Open judge: the per-hole input/output formats could not
be verified from public pages without downloading the site's kit,
which was out of bounds for this build, so each hole's assumed format
is stated in SOLUTIONS.md instead of being presented as judge-verified.
Holes 4–10 (say, roman, spiral, life, factors, maze, calc) were not
attempted.
