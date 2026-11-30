"""
PERSONAL EXPENSE TRACKER
Computational Thinking and Programming | Milestone 2
Offline, menu-driven expense tracker using Python and CSV storage.

Run: python expense_tracker.py
The program creates expenses.csv and budget.json in the same folder when needed.
"""
import csv
import json
import math
from datetime import datetime
from pathlib import Path
from collections import defaultdict

DATA_FILE = Path(__file__).with_name("expenses.csv")
BUDGET_FILE = Path(__file__).with_name("budget.json")
FIELDS = ["date", "description", "category", "amount", "note"]
DEFAULT_CATEGORIES = [
    "Food", "Transport", "Education", "Shopping", "Bills", "Other"
]


def validate_expense(date_text, description, category, amount_text):
    """Validate required transaction fields and return (valid, message, amount)."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        return False, "Date must be a real date in YYYY-MM-DD format.", None
    if not description.strip():
        return False, "Description cannot be blank.", None
    if not category.strip():
        return False, "Category cannot be blank.", None
    try:
        amount = float(amount_text)
    except (TypeError, ValueError):
        return False, "Amount must be numeric.", None
    if not math.isfinite(amount) or amount <= 0:
        return False, "Amount must be greater than zero.", None
    return True, "Valid expense.", round(amount, 2)


def load_records():
    """Read all transactions from CSV; return an empty list if file is absent."""
    if not DATA_FILE.exists():
        return []
    records = []
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row["amount"] = float(row["amount"])
                    datetime.strptime(row["date"], "%Y-%m-%d")
                    records.append(row)
                except (ValueError, TypeError, KeyError):
                    # Ignore malformed rows instead of stopping the application.
                    continue
    except (OSError, csv.Error) as error:
        print(f"Could not read the data file: {error}")
    return records


def save_record(record):
    """Append one valid transaction to CSV, writing a header when required."""
    file_exists = DATA_FILE.exists() and DATA_FILE.stat().st_size > 0
    try:
        with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)
        return True
    except OSError as error:
        print(f"Could not save the expense: {error}")
        return False


def add_expense():
    print("\n--- Add Expense ---")
    date_text = input("Date (YYYY-MM-DD): ").strip()
    description = input("Description: ").strip()
    category = input("Category (Food/Transport/Education/Shopping/Bills/Other): ").strip()
    amount_text = input("Amount: ").strip()
    note = input("Optional note: ").strip()

    valid, message, amount = validate_expense(
        date_text, description, category, amount_text
    )
    if not valid:
        print("Invalid expense:", message)
        return

    record = {
        "date": date_text,
        "description": description,
        "category": category.title(),
        "amount": amount,
        "note": note
    }
    if save_record(record):
        print("Expense saved successfully.")


def view_records(records=None):
    """Display all supplied records or load and display all saved records."""
    if records is None:
        records = load_records()
    print("\n--- Expense History ---")
    if not records:
        print("No expense records found.")
        return

    print(f"{'Date':<12} {'Description':<22} {'Category':<15} {'Amount':>10} Note")
    print("-" * 78)
    for item in sorted(records, key=lambda x: x["date"]):
        print(
            f"{item['date']:<12} {item['description'][:21]:<22} "
            f"{item['category'][:14]:<15} {item['amount']:>10.2f} "
            f"{item.get('note', '')}"
        )


def filter_records(records, start_date=None, end_date=None, category=None):
    """Return transactions matching optional inclusive date and category filters."""
    filtered = []
    for record in records:
        record_date = datetime.strptime(record["date"], "%Y-%m-%d").date()
        if start_date and record_date < start_date:
            continue
        if end_date and record_date > end_date:
            continue
        if category and record["category"].casefold() != category.casefold():
            continue
        filtered.append(record)
    return filtered


def calculate_total(records):
    """Calculate total spending for the supplied records."""
    return round(sum(item["amount"] for item in records), 2)


def category_summary(records):
    """Return category totals in descending order of expenditure."""
    totals = defaultdict(float)
    for item in records:
        totals[item["category"]] += item["amount"]
    return sorted(
        ((name, round(total, 2)) for name, total in totals.items()),
        key=lambda pair: pair[1],
        reverse=True
    )


def summary_menu():
    records = load_records()
    print("\n--- Spending Summary ---")
    print("1. All recorded expenses")
    print("2. Select date range")
    choice = input("Choose: ").strip()

    selected = records
    period_label = "All recorded dates"

    if choice == "2":
        try:
            start = datetime.strptime(input("Start date (YYYY-MM-DD): ").strip(), "%Y-%m-%d").date()
            end = datetime.strptime(input("End date (YYYY-MM-DD): ").strip(), "%Y-%m-%d").date()
            if start > end:
                print("Start date cannot be after end date.")
                return
            selected = filter_records(records, start, end)
            period_label = f"{start} to {end}"
        except ValueError:
            print("Please enter valid dates in YYYY-MM-DD format.")
            return
    elif choice != "1":
        print("Invalid selection.")
        return

    print(f"\nPeriod: {period_label}")
    if not selected:
        print("No records found for this period.")
        return

    print(f"Total expenses: {calculate_total(selected):.2f}")
    print("\nCategory-wise expenditure:")
    for category, total in category_summary(selected):
        print(f"  {category}: {total:.2f}")
    highest = category_summary(selected)[0]
    print(f"Highest spending category: {highest[0]} ({highest[1]:.2f})")


def filter_menu():
    records = load_records()
    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Filter by date range")
    choice = input("Choose: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip()
        if not category:
            print("Category cannot be blank.")
            return
        selected = filter_records(records, category=category)
    elif choice == "2":
        try:
            start = datetime.strptime(input("Start date (YYYY-MM-DD): ").strip(), "%Y-%m-%d").date()
            end = datetime.strptime(input("End date (YYYY-MM-DD): ").strip(), "%Y-%m-%d").date()
            if start > end:
                print("Start date cannot be after end date.")
                return
            selected = filter_records(records, start, end)
        except ValueError:
            print("Please enter valid dates in YYYY-MM-DD format.")
            return
    else:
        print("Invalid selection.")
        return

    view_records(selected)


def load_budget():
    if not BUDGET_FILE.exists():
        return None
    try:
        with BUDGET_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return float(data["monthly_budget"])
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        return None


def save_budget(amount):
    try:
        with BUDGET_FILE.open("w", encoding="utf-8") as file:
            json.dump({"monthly_budget": amount}, file, indent=4)
        return True
    except OSError as error:
        print(f"Could not save the budget: {error}")
        return False


def budget_summary():
    print("\n--- Monthly Budget ---")
    current = load_budget()
    if current is None:
        print("No monthly budget has been set.")
    else:
        print(f"Current monthly budget: {current:.2f}")

    print("1. Set/update budget")
    print("2. View current month's budget status")
    choice = input("Choose: ").strip()

    if choice == "1":
        try:
            amount = float(input("Enter monthly budget: ").strip())
            if not math.isfinite(amount) or amount < 0:
                print("Budget cannot be negative.")
                return
            if save_budget(round(amount, 2)):
                print("Monthly budget saved.")
        except ValueError:
            print("Budget must be a valid number.")
    elif choice == "2":
        budget = load_budget()
        if budget is None:
            print("Please set a budget first.")
            return
        today = datetime.today()
        month_records = [
            r for r in load_records()
            if r["date"][:7] == today.strftime("%Y-%m")
        ]
        spent = calculate_total(month_records)
        remaining = round(budget - spent, 2)
        print(f"Month: {today.strftime('%B %Y')}")
        print(f"Budget: {budget:.2f}")
        print(f"Recorded spending: {spent:.2f}")
        if remaining >= 0:
            print(f"Remaining budget: {remaining:.2f}")
        else:
            print(f"Budget exceeded by: {abs(remaining):.2f}")
    else:
        print("Invalid selection.")


def main_menu():
    """Repeat menu actions until the user chooses Exit."""
    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add expense")
