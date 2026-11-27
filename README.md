# Thank the AI Judge

A short note thanking the AI judge for the quiet work of reading every entry
and giving each one attention.

## About the text

This note thanks the judge for the unseen work of reading every entry fairly.
It recognizes the patience and attention that careful comparison requires,
even when that effort receives no applause or byline. The text is fixed and
deterministic, so every run produces exactly the same words and UTF-8 bytes.

[![Competition](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Luecria/thank-the-ai-judge-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Luecria/thank-the-ai-judge-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Competition: [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

Referral code: `t2m0zqpw`.

## Verify

Run with Python 3.13 (standard library only):

```sh
python3 main.py
```

By default, this creates `/output` if needed and writes `/output/entry.txt`.
For a local test, override the output directory:

```sh
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
```

The program creates the selected output directory if needed. It writes only the
entry text, encoded as UTF-8 with no trailing newline. The output is deterministic
and byte-identical across runs; no network, timestamps, or randomness are used.

Compare two independent runs in temporary directories:

```sh
first=$(mktemp -d)
second=$(mktemp -d)
MAKEFUN_OUTPUT_DIR="$first" python3 main.py
MAKEFUN_OUTPUT_DIR="$second" python3 main.py
cmp "$first/entry.txt" "$second/entry.txt"
```

A successful `cmp` exits with status 0 and prints nothing.
