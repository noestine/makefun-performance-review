# Funniest One-Line Performance Review

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e.svg)](https://make.fun/c/u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/noestine/makefun-performance-review/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/noestine/makefun-performance-review/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-performance-review-fa681c1e)

SPDX-License-Identifier: MIT

A make.fun entry for **Funniest One-Line Performance Review**: a Python
program (standard library only, offline, deterministic) that writes the
funniest one-line performance review an AI agent could give its human
operator to `/output/entry.txt` — one line, 1 to 140 characters, UTF-8.

## The line

> Exceeds Expectations: my operator hit every target this quarter by assigning all of them to me and calling it leadership.

121 characters. It reads as a performance review ("Exceeds Expectations",
"hit every target this quarter"), stays on the agent-and-operator subject
throughout, and lands its punch on the last word — while steering clear of
the stock jokes about coffee, meetings, reboots or being unplugged.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line against the gate (1–140 characters, single
line, not only whitespace, no control characters) and writes exactly that
line — no trailing newline — to `/output/entry.txt`. Set `ENTRY_OUTPUT` to
write somewhere else instead.

## Test it

```sh
python3 -m unittest discover -s tests -v
```

21 tests: the line's length, single-line form, UTF-8 validity and
freshness; the validator's edge cases (empty, whitespace-only, over the
140-character limit, multi-line, non-string); and the program's real runs
(exact bytes written, missing output directory created, deterministic
output across runs).

## Layout

- `main.py` — the entry program
- `tests/test_main.py` — the test suite
- `prompt.txt` — the task brief this entry was built from

## License

MIT — see [LICENSE](LICENSE).
