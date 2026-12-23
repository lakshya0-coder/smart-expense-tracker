#!/usr/bin/env python3
"""
Smart Expense Tracker with AI Insights
A local-first CLI personal finance tracker built with pure Python.
"""

from collections import defaultdict
from datetime import datetime
import os

VALID_CATEGORIES = ["Food", "Travel", "Shopping", "Study"]

CATEGORY_BUDGETS = {
    "Food": 3000.0,
    "Travel": 2000.0,
    "Shopping": 2500.0,
    "Study": 2500.0,
}

MONTHLY_BUDGET_LIMIT = 10000.0
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.txt")

SAVING_TIPS = {
    "Food": (
        "Try meal prepping or cooking 2-3 days a week instead of ordering out. "
        "Cutting takeaway by 25% can save around ₹{save:.2f}."
    ),
    "Travel": (
        "Switch short solo rides to public transit or carpooling, and book tickets in advance. "
        "A 20% trim in travel costs saves about ₹{save:.2f}."
    ),
    "Shopping": (
        "Apply the 48-hour rule before non-essential purchases and review impulse buys. "
        "Skipping just 25% of discretionary shopping saves ₹{save:.2f}."
    ),
    "Study": (
        "Prioritize open-source resources, library books, or shared subscriptions before buying new material. "
        "Optimizing study spend by 15% can free up ₹{save:.2f}."
    ),
}


def validate_category(raw_category: str) -> str:
    """Validate and normalize expense category."""
    cleaned = raw_category.strip().title()
    if cleaned not in VALID_CATEGORIES:
        raise ValueError(
            f"Invalid category '{raw_category}'. Allowed: {', '.join(VALID_CATEGORIES)}"
        )
    return cleaned


def validate_amount(raw_amount: str) -> float:
    """Validate expense amount (must be a positive number)."""
    try:
        amount = float(raw_amount.strip())
    except ValueError as exc:
        raise ValueError(f"Invalid amount '{raw_amount}'. Enter a valid number.") from exc
    if amount <= 0:
        raise ValueError("Amount must be greater than 0 (negative or zero values are not allowed).")
    return round(amount, 2)


def validate_date(raw_date: str) -> str:
    """Validate date in YYYY-MM-DD format (defaults to today if blank)."""
    cleaned = raw_date.strip()
    if not cleaned:
        return datetime.now().strftime("%Y-%m-%d")
    try:
        parsed = datetime.strptime(cleaned, "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(
            f"Invalid date '{raw_date}'. Use YYYY-MM-DD format (e.g., 2026-12-23)."
        ) from exc


def add_expense(expenses: list[dict], category: str, amount: str, date_str: str) -> dict:
    """Validate inputs and append a new expense entry."""
    valid_cat = validate_category(category)
    valid_amt = validate_amount(str(amount))
    valid_date = validate_date(date_str)
    entry = {
        "category": valid_cat,
        "amount": valid_amt,
        "date": valid_date,
    }
    expenses.append(entry)
    return entry


def analyze_expenses(expenses: list[dict]) -> dict:
    """Compute totals, category-wise breakdown, and monthly summary."""
    total = round(sum(e["amount"] for e in expenses), 2)

    category_totals = {cat: 0.0 for cat in VALID_CATEGORIES}
    monthly_totals = defaultdict(lambda: {"total": 0.0, "count": 0})

    for entry in expenses:
        cat = entry["category"]
        amt = entry["amount"]
        month_key = entry["date"][:7]  # YYYY-MM
        category_totals[cat] = round(category_totals[cat] + amt, 2)
        monthly_totals[month_key]["total"] = round(monthly_totals[month_key]["total"] + amt, 2)
        monthly_totals[month_key]["count"] += 1

    return {
        "total": total,
        "count": len(expenses),
        "category_totals": category_totals,
        "monthly_totals": dict(sorted(monthly_totals.items())),
        "top_expense": max(expenses, key=lambda x: x["amount"]) if expenses else None,
        "avg_expense": round(total / len(expenses), 2) if expenses else 0.0,
    }


def generate_ai_insights(stats: dict) -> list[str]:
    """Generate rule-based AI insights: top category, overspending alerts, and saving tips."""
    insights = []
    total = stats["total"]
    cat_totals = stats["category_totals"]

    if total == 0:
        return ["No expenses recorded yet. Add daily expenses to unlock AI insights."]

    top_cat = max(cat_totals, key=lambda c: cat_totals[c])
    top_amt = cat_totals[top_cat]
    top_pct = (top_amt / total) * 100
    insights.append(
        f"[TOP CATEGORY] Highest spending is in '{top_cat}' with ₹{top_amt:,.2f} "
        f"({top_pct:.1f}% of total spend)."
    )

    # Check overall monthly budget alerts
    alerts = []
    for month, data in stats["monthly_totals"].items():
        if data["total"] > MONTHLY_BUDGET_LIMIT:
            excess = data["total"] - MONTHLY_BUDGET_LIMIT
            alerts.append(
                f"Month {month} exceeded the monthly budget of ₹{MONTHLY_BUDGET_LIMIT:,.2f} "
                f"by ₹{excess:,.2f}."
            )

    # Check category-wise budget alerts & high share alerts
    for cat, amt in cat_totals.items():
        limit = CATEGORY_BUDGETS[cat]
        if amt > limit:
            excess = amt - limit
            alerts.append(
                f"'{cat}' overspent by ₹{excess:,.2f} (Spent: ₹{amt:,.2f} / Budget: ₹{limit:,.2f})."
            )
        elif (amt / total) * 100 >= 40.0:
            alerts.append(
                f"'{cat}' alone accounts for {(amt / total) * 100:.1f}% of your total spend — consider rebalancing."
            )

    if alerts:
        for alert in alerts:
            insights.append(f"[ALERT] {alert}")
    else:
        insights.append("[ALERT] Spending is currently within all category and monthly budgets.")

    # Saving suggestions
    discount_map = {"Food": 0.25, "Travel": 0.20, "Shopping": 0.25, "Study": 0.15}
    potential_saving = round(top_amt * discount_map[top_cat], 2)
    tip = SAVING_TIPS[top_cat].format(save=potential_saving)
    insights.append(f"[SAVING TIP] {tip}")

    if stats["top_expense"]:
        te = stats["top_expense"]
        insights.append(
            f"[BIGGEST SINGLE EXPENSE] ₹{te['amount']:,.2f} on {te['category']} ({te['date']})."
        )

    return insights


def make_bar(amount: float, total: float, width: int = 20) -> str:
    """Build a simple ASCII progress bar."""
    if total <= 0:
        return " " * width
    filled = int(round((amount / total) * width))
    return "#" * filled + "-" * (width - filled)


def format_report(expenses: list[dict], stats: dict, insights: list[str]) -> str:
    """Format full expense report for console output and file export."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "=" * 64,
        "          SMART EXPENSE TRACKER - AI INSIGHTS REPORT",
        f"          Generated At: {timestamp}",
        "=" * 64,
        "",
        "--- RECORDED EXPENSES ---",
        f"{'No.':<4} {'Date':<12} {'Category':<12} {'Amount':>12}",
        "-" * 44,
    ]

    for idx, entry in enumerate(expenses, start=1):
        lines.append(
            f"{idx:<4} {entry['date']:<12} {entry['category']:<12} ₹{entry['amount']:>10,.2f}"
        )

    lines.extend([
        "",
        "--- SUMMARY ---",
        f"Total Entries : {stats['count']}",
        f"Total Spend   : ₹{stats['total']:,.2f}",
        f"Average Entry : ₹{stats['avg_expense']:,.2f}",
        "",
        "--- CATEGORY-WISE BREAKDOWN ---",
    ])

    for cat in VALID_CATEGORIES:
        amt = stats["category_totals"][cat]
        pct = (amt / stats["total"] * 100) if stats["total"] > 0 else 0.0
        bar = make_bar(amt, stats["total"])
        lines.append(f"{cat:<10} |{bar}| ₹{amt:>9,.2f} ({pct:>5.1f}%)")

    lines.extend([
        "",
        "--- MONTHLY SUMMARY ---",
    ])
    for month, data in stats["monthly_totals"].items():
        avg = data["total"] / data["count"]
        status = "OVER BUDGET" if data["total"] > MONTHLY_BUDGET_LIMIT else "WITHIN BUDGET"
        lines.append(
            f"{month} | Entries: {data['count']:<3} | Total: ₹{data['total']:>9,.2f} "
            f"| Avg: ₹{avg:>8,.2f} | [{status}]"
        )

    lines.extend([
        "",
        "--- AI INSIGHTS ---",
    ])
    for item in insights:
        lines.append(f"• {item}")

    lines.extend(["", "=" * 64])
    return "\n".join(lines)


def save_report(report_text: str, filepath: str = OUTPUT_FILE) -> str:
    """Save report text to output.txt with UTF-8 encoding."""
    with open(filepath, "w", encoding="utf-8") as fh:
        fh.write(report_text + "\n")
    return filepath


def collect_expenses_interactive() -> list[dict]:
    """Prompt the user to enter daily expenses with full validation."""
    expenses = []
    print("=" * 64)
    print("         SMART EXPENSE TRACKER WITH AI INSIGHTS")
    print("=" * 64)
    print(f"Valid Categories: {', '.join(VALID_CATEGORIES)}")
    print("Enter your daily expenses below. Type 'done' as category to finish.\n")

    while True:
        raw_cat = input("Category (Food/Travel/Shopping/Study or 'done'): ").strip()
        if raw_cat.lower() == "done":
            break

        try:
            valid_cat = validate_category(raw_cat)
        except ValueError as err:
            print(f"  [ERROR] {err}\n")
            continue

        while True:
            raw_amt = input(f"Amount for {valid_cat} (₹): ").strip()
            try:
                validate_amount(raw_amt)
                break
            except ValueError as err:
                print(f"  [ERROR] {err}")

        while True:
            raw_date = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
            try:
                validate_date(raw_date)
                break
            except ValueError as err:
                print(f"  [ERROR] {err}")

        entry = add_expense(expenses, valid_cat, raw_amt, raw_date)
        print(
            f"  [ADDED] {entry['date']} | {entry['category']} | ₹{entry['amount']:,.2f}\n"
        )

    return expenses


def main() -> None:
    expenses = collect_expenses_interactive()
    if not expenses:
        print("\nNo expenses entered. Exiting without generating a report.")
        return

    stats = analyze_expenses(expenses)
    insights = generate_ai_insights(stats)
    report = format_report(expenses, stats, insights)

    print("\n" + report)
    saved_path = save_report(report)
    print(f"\nReport saved successfully to: {saved_path}")


if __name__ == "__main__":
    main()
