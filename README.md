# CPS-5301 Assignment 1: Keanu's Candy receipt printer

Kean University, CPS-5301 Advanced Software Engineering, Fall 2026.

## What this assignment was

A small Python program that prints receipts for the Keanu's Candy counter. The
code itself was simple on purpose. The real assignment was **working like a
software team in Git**: each student took one GitLab issue, did it on their own
branch, opened a merge request, got it reviewed by a teammate, and merged it to
`main`.

## Why it was done this way

The goal was to practice the workflow that real teams use, not just write code:

- **One issue, one branch, one merge request**, so every change is small and
  easy to review.
- **One commit per part of the issue**, each with an imperative subject line,
  a body that explains the change, and a `Refs: #5` trailer that links it to
  the issue.
- **A teammate reviews every merge request before it reaches `main`**, so no
  one merges unchecked code.

## My part

I owned issue #5, which added two lines to the receipt in `candy/receipt.py`:

1. An opening-hours line: `Open daily 10 AM to 6 PM`
2. A closing line: `Thank you for visiting!`

I did each part as its own commit on the branch `feature/thompmic`. In review, a
teammate asked me to shorten my code comments, so I pushed a follow-up commit.
After approval, I merged it (merge request !2, which closed #5). I also reviewed
a teammate's merge request with a line comment, and helped another teammate
redo his branch so its commits followed the team's message rules.

My commits are on the `feature/thompmic` branch of this repo, and `main` holds
the merged result.

## What I learned

- Writing commit messages a reviewer can understand without opening the code.
- Answering review comments with a new commit instead of rewriting history.
- Why an open review thread blocks a merge, and when to resolve it.

The issues and merge requests lived on the course's GitLab. This repo is a
copy of the code and its history.

---

## Original course README

A receipt printer for the Keanu's Candy counter on campus. The cashier types an
order as product codes and quantities, and the program prints the receipt:

```bash
python -m candy gummy_bears=2 lollipop=1
```

## Setup

You need Git and Python 3.9 or newer.

```bash
git clone <your team's SSH clone address from GitLab>
cd <project folder>
```

Running the program creates `__pycache__/` folders on your machine;
`.gitignore` keeps them out of the repository.

## Project layout

| Path | What it holds |
| --- | --- |
| `candy/catalog.py` | Products and prices |
| `candy/money.py` | Formatting cents as dollars |
| `candy/pricing.py` | Line totals and order totals |
| `candy/order.py` | Reading `code=quantity` input |
| `candy/receipt.py` | The printed receipt |
| `candy/cli.py` | The command-line entry point |
| `.gitlab/` | Merge request and issue templates |

## Working on this project

Follow the team workflow in the assignment handout. Every change reaches `main`
through a reviewed merge request.
