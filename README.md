# Expense Tracker Cleaner

A Python script that cleans messy expense data and generates a spending summary.

## What it does
- Fixes inconsistent date formats (e.g. `01/06/2026` vs `2026-06-01`)
- Standardizes category names (removes casing and whitespace issues like `food` vs `Food` vs `FOOD`)
- Handles missing and invalid values (blank cells, non-numeric entries)
- Removes duplicate entries
- Generates category-wise and monthly spending summaries

## How to run
1. Install dependencies:
   ```
   pip install pandas openpyxl
   ```
2. Place your expense CSV in this folder as `student_expenses.csv` (columns: `Date`, `Category`, `Amount`, `Notes`)
3. Run:
   ```
   python clean_expenses.py
   ```
4. Output files generated:
   - `cleaned_expenses.csv` — the cleaned dataset
   - `category_summary.csv` — total spending by category

## Sample output

Category-wise totals from sample data:

| Category      | Amount |
|---------------|--------|
| Transport     | 4285   |
| Food          | 1120   |
| Entertainment | 850    |
| Books         | 395    |
| Misc          | 329    |
| Uncategorized | 280    |
| Rent          | 75     |

## Tech used
Python, pandas, openpyxl
