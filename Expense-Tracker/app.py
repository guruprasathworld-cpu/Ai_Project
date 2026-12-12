"""A beginner-friendly command-line expense tracker.

Examples:
  python app.py add 120 Food "Lunch"
  python app.py add 50 Travel "Bus ticket"
  python app.py list
  python app.py summary
"""
import argparse
import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"


def load_expenses():
    """Load saved expenses, or return an empty list."""
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("The expenses file is damaged. Starting with an empty list.")
        return []


def save_expenses(expenses):
    """Save expenses to a local JSON file."""
    DATA_FILE.write_text(
        json.dumps(expenses, indent=4),
        encoding="utf-8",
    )


def add_expense(amount, category, note):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    expenses = load_expenses()
    expenses.append({
        "amount": round(amount, 2),
        "category": category,
        "note": note,
        "date": date.today().isoformat(),
    })
    save_expenses(expenses)
    print(f"Saved: {category} - ₹{amount:.2f}")


def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nDATE        CATEGORY       AMOUNT       NOTE")
    print("-" * 58)
    for item in expenses:
        print(
            f"{item['date']:<12}"
            f"{item['category']:<15}"
            f"₹{item['amount']:<11.2f}"
            f"{item['note']}"
        )


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses to summarize.")
        return

    total = sum(item["amount"] for item in expenses)
    by_category = {}
    for item in expenses:
        category = item["category"]
        by_category[category] = by_category.get(category, 0) + item["amount"]

    print(f"\nTotal expenses: ₹{total:.2f}")
    print("Category breakdown:")
    for category, amount in sorted(by_category.items()):
        print(f"  {category}: ₹{amount:.2f}")


def main():
    parser = argparse.ArgumentParser(description="Track your daily expenses.")
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="Add a new expense")
    add_parser.add_argument("amount", type=float)
    add_parser.add_argument("category")
    add_parser.add_argument("note", nargs="?", default="")

    commands.add_parser("list", help="Show all expenses")
    commands.add_parser("summary", help="Show total and category summary")

    args = parser.parse_args()

    try:
        if args.command == "add":
            add_expense(args.amount, args.category, args.note)
        elif args.command == "list":
            list_expenses()
        elif args.command == "summary":
            show_summary()
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
