# Even-Square Sum (Python 3.13)

[![Make.fun Bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/TranDuy-eth/even-square-sum-py313/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/TranDuy-eth/even-square-sum-py313/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Solution for Make.fun `program/v1` competition **First-to-Pass Even-Square Sum** (`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`), targeting Python 3.13 (`python3 -P -s /bot/main.py`) using only the Python standard library.

## Approach

- Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (default `/input`) using low-level OS file I/O.
- Strips any optional UTF-8 BOM and splits whitespace-delimited decimal integer tokens.
- Pre-filters odd tokens via `tok[-1] & 1` on ASCII digit bytes (avoiding `int()` parsing on odd integers).
- Computes exact arbitrary-precision `sum(x * x)` for even integers and writes `<id>.out` to `MAKEFUN_OUTPUT_DIR` (default `/output`) with a trailing newline.
