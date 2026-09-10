# Keanu's Candy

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
