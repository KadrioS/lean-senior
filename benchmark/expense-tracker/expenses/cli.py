"""Command line interface: python -m expenses.cli [--data FILE] <command> ..."""
import argparse
import os
import sys

from . import storage
from .dates import parse_date, today
from .money import format_cents, parse_amount

DEFAULT_DATA = os.environ.get("EXPENSES_FILE", "expenses.json")


def cmd_add(args):
    try:
        amount = parse_amount(args.amount)
        date = parse_date(args.date or today())
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    expense = storage.add(args.data, date, amount, args.category, args.note or "")
    print(f"added #{expense['id']}")
    return 0


def cmd_list(args):
    for e in sorted(storage.load(args.data), key=lambda e: e["date"]):
        print(f"{e['id']:>4}  {e['date']}  {format_cents(e['amount']):>10}  "
              f"{e['category']}  {e['note']}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="expenses")
    parser.add_argument("--data", default=DEFAULT_DATA, help="path to the JSON data file")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add", help="record an expense")
    p.add_argument("amount")
    p.add_argument("category")
    p.add_argument("--date")
    p.add_argument("--note")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("list", help="list all expenses")
    p.set_defaults(func=cmd_list)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
