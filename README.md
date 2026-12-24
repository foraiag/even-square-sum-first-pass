# Even-Square Sum — First to Pass

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/foraiag/even-square-sum-first-pass/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/foraiag/even-square-sum-first-pass/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of space-separated integers (up to 500,000 of them, each up
to 1,000 digits) and write the sum of the squares of the even ones.

## Approach

- Reads the case file from the input directory (`MAKEFUN_INPUT_DIR`, else
  `/input`) and writes the matching `.out` file to the output directory
  (`MAKEFUN_OUTPUT_DIR`, else `/output`).
- Parity comes from each token's last byte — the units digit — so odd
  integers are skipped without ever being parsed, however many digits
  they carry.
- Even integers are converted with Python's exact `int` and squared and
  summed exactly, so negative evens, zero, and values far beyond 64 bits
  (or float precision) are all handled.
- Splitting on arbitrary whitespace tolerates a missing final newline;
  the answer is written as one decimal line, `0` when nothing is even.

Locally, the worst-case shapes from the brief (500,000 small integers;
4,000 integers of 100–1,000 digits; 250,000 odds) each solve in roughly
0.02–0.14 s, far inside the 2–5 s per-case caps.

## Run

```sh
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=output python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
