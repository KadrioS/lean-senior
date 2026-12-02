"""JSON file storage for expenses.

Each expense is a dict: {"id": int, "date": "YYYY-MM-DD", "amount": int cents,
"category": str, "note": str}.
"""
import json
import os


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, expenses):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)
    os.replace(tmp, path)


def add(path, date, amount, category, note=""):
    expenses = load(path)
    next_id = max((e["id"] for e in expenses), default=0) + 1
    expense = {"id": next_id, "date": date, "amount": amount,
               "category": category, "note": note}
    expenses.append(expense)
    save(path, expenses)
    return expense
