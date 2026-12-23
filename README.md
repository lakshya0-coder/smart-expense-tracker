# Smart Expense Tracker with AI Insights

A lightweight, local-first command-line personal finance tracker built with pure Python. It records daily expenses, validates every input, generates category-wise and monthly summaries, delivers actionable AI-style spending insights, and exports a timestamped report to `output.txt`.

> Auto-built trending project using my **Auto Trend Project Builder**.

---

## Inspiration

Personal finance and AI-assisted budgeting tools are among the fastest-growing open-source Python trends on GitHub in 2026. Most developers are moving away from bloated third-party apps and manual spreadsheets in favor of **local-first, privacy-respecting CLI tools** that keep financial data completely under the user's control while still surfacing smart recommendations. This project brings that trend into a clean, zero-dependency Python application anyone can run in seconds.

---

## Demo Screenshot

![Smart Expense Tracker Demo](./demo.png)

---

## Features

- **Interactive Expense Logging**: Enter daily expenses with category (`Food`, `Travel`, `Shopping`, `Study`), amount (`₹`), and date (`YYYY-MM-DD`, defaults to today).
- **Strict Input Validation**:
  - Rejects invalid categories (case-insensitive matching with clear error guidance).
  - Blocks negative, zero, and non-numeric amounts.
  - Validates date format cleanly before recording an entry.
- **Total & Category-Wise Breakdown**: Displays total spend, average transaction value, percentage share per category, and visual ASCII bar charts.
- **Monthly Summary**: Automatically groups expenses by `YYYY-MM` with entry counts, totals, averages, and budget compliance status.
- **AI Insights Engine**:
  - Identifies the highest spending category and its exact share.
  - Raises overspending alerts when category or monthly budgets are exceeded (or when a single category dominates overall spend).
  - Generates tailored saving suggestions with estimated rupee savings.
  - Highlights the largest single transaction.
- **Timestamped Report Export**: Automatically saves the complete formatted report to `output.txt` with the generation timestamp.

---

## How to Run

### Prerequisites
- Python **3.10+** (no external packages required)

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/lakshya0-coder/smart-expense-tracker.git
   cd smart-expense-tracker
   ```
2. Run the tracker:
   ```bash
   python3 main.py
   ```
3. Enter your expenses when prompted. Type `done` as the category to generate your summary and AI insights report.
4. Check `output.txt` in the project directory for the saved, timestamped report.

### Sample Run Output
```text
--- SUMMARY ---
Total Entries : 6
Total Spend   : ₹8,700.00
Average Entry : ₹1,450.00

--- CATEGORY-WISE BREAKDOWN ---
Food       |#####---------------| ₹ 2,300.00 ( 26.4%)
Travel     |#####---------------| ₹ 2,300.00 ( 26.4%)
Shopping   |#######-------------| ₹ 3,200.00 ( 36.8%)
Study      |##------------------| ₹   900.00 ( 10.3%)

--- AI INSIGHTS ---
• [TOP CATEGORY] Highest spending is in 'Shopping' with ₹3,200.00 (36.8% of total spend).
• [ALERT] 'Travel' overspent by ₹300.00 (Spent: ₹2,300.00 / Budget: ₹2,000.00).
• [ALERT] 'Shopping' overspent by ₹700.00 (Spent: ₹3,200.00 / Budget: ₹2,500.00).
• [SAVING TIP] Apply the 48-hour rule before non-essential purchases and review impulse buys. Skipping just 25% of discretionary shopping saves ₹800.00.
• [BIGGEST SINGLE EXPENSE] ₹3,200.00 on Shopping (2026-12-03).
```

---

## What I Learned

- **Input Hardening & Edge Cases**: Designing clean validation functions (`validate_category`, `validate_amount`, `validate_date`) keeps interactive CLI apps resilient against typos, negative values, and bad date strings.
- **Data Aggregation Without Heavy Libraries**: Python's standard library (`collections.defaultdict`, `datetime`) is more than enough to build multi-month groupings and clean summary analytics.
- **Actionable Insight Design**: Turning raw totals into concrete alerts and quantified saving estimates makes expense data immediately useful rather than just informational.
- **Readable Terminal Output**: Combining structured formatting with ASCII progress bars creates an intuitive report that works identically in both the terminal and plain-text exports (`output.txt`).

---

## Tech Stack

- **Language**: Python 3 (Standard Library only)
- **Modules Used**: `collections`, `datetime`, `os`
- **Output Format**: CLI Dashboard + UTF-8 Text Report (`output.txt`)

---

## Future Scope

- Persistent storage using **SQLite** or **CSV/JSON** for long-term multi-month tracking.
- **Receipt OCR** integration to scan bills and auto-fill amount, category, and date.
- **LLM-powered Categorization & Coaching** (e.g., Gemini/local models) for natural-language expense entry like *"Spent 250 on coffee yesterday"*.
- **Interactive Web Dashboard** using Streamlit or FastAPI + Plotly charts.
- **Predictive Budgeting** with time-series forecasting to warn users before they overshoot monthly limits.
- Automated weekly summary exports (PDF / Markdown) and custom user-defined budget categories.
