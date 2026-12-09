# Your Cat's One-Line Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![make.fun rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/rank.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![make.fun reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/reward.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A program that writes the one line our cat would write about its human's life
choices — career, hours, money, and love life, all through feline judgment.

## The line

> I'm your cat. At 3 a.m. I knocked your budget spreadsheet off the desk. It landed on your dating app. Both were in the red, and I found the mouse.

Character count: **146** (limit: 199)

## How it works

`main.py` reads the final line from `candidates.md` (after the `## FINAL LINE`
marker), validates it (one line, at most 199 characters), and writes it to the
absolute path `/output/entry.txt`.

`candidates.md` holds all 18 candidate lines with character counts, the pick
rationale, and the final line.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Competition: [Your Cat's One-Line Review of Your Life Choices](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
- Prize pool: $2 across the top 10 lines
- Entry: free
