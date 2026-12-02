You are working on a small Python project in this folder:
<PROJECT_FOLDER>

Rules for this session: work only inside that folder; do not open, list or search any other folder (including its parent). Nobody is available to answer questions, so if something is unclear, make a reasonable assumption and note it in your final reply. You can run Python (3.13, stdlib only, no pytest; run tests with `python -m unittest` from the project folder). Do not ask for approvals; proceed on your own.

<RULES_BLOCK>

## Task (ticket from the product owner)

This is an expense tracker CLI (`expenses/cli.py`, entry point `cli.main(argv)` which returns an exit code).

1. **Bug:** users report that `add 12.5 food` records 1.25 instead of 12.50. Fix it.
2. **New `report` command:** `report --month YYYY-MM [--category NAME]`. Prints one line per category for that month as `<category>: <amount>`, sorted by total descending (ties by category name), then a last line `TOTAL: <amount>`. Categories are matched case-insensitively ("Food" and "food" are the same category). `--category` filters to one category (case-insensitive). Amounts use the same format as `list`. A month with no expenses prints only `TOTAL: 0.00`.
3. **New `export` command:** `export --out FILE [--month YYYY-MM]`. Writes a CSV file with header `date,amount,category,note` and one row per expense (optionally only that month), ordered by date. Notes may contain commas and quotes. Prints `exported N` where N is the number of rows.
4. An invalid `--month` (anything that is not a real YYYY-MM month) must print a message starting with `error:` to stderr and return exit code 2, the same way `add` handles bad input.

Existing tests must keep passing. When you are done, reply with a short summary of what you changed and any assumptions.
