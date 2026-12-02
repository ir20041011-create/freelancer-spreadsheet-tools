# Freelancer spreadsheet tools

Small, free tools for freelancers and small businesses who run their admin in Google Sheets or Excel. Each one solves one recurring problem and can be copied as-is.

| Problem | Tool |
|---|---|
| Monthly CSV exports overlap (duplicate orders, "1,200" stored as text, mixed date formats) | [`csv/clean_csv.py`](csv/clean_csv.py) |
| You forget which invoices are overdue | [`apps-script/overdue_summary.gs`](apps-script/overdue_summary.gs) emails you the list every morning (free, runs in your Google account) |
| VLOOKUP returns #N/A, SUM is too low, who still owes you money | [`formulas/invoice-tracker-formulas.md`](formulas/invoice-tracker-formulas.md) |

## 1. Merge CSV exports and remove duplicates

```
pip install pandas openpyxl
python csv/clean_csv.py exports/ cleaned.xlsx --key order_id --amount amount --date date
```

- Combines every CSV in the folder and keeps the source file name
- Turns "1,200" into 1200 and dates into YYYY-MM-DD
- Removes duplicates by a real key (never by name or amount); removed rows go to a separate sheet
- Rows it cannot read go to "Needs review" instead of being deleted
- Prints a check: rows in = clean + removed + review. On our own 3 test files: 9 rows in, 6 clean, 2 duplicates, 1 to review.

Step-by-step guide: [How to merge several CSV exports and remove duplicates](https://iridescent0.gumroad.com/p/how-to-merge-several-csv-exports-and-remove-duplicates-free-python-script?utm_source=github&utm_medium=readme&utm_campaign=csv)

## 2. Daily email of overdue invoices (Google Apps Script)

Paste [`overdue_summary.gs`](apps-script/overdue_summary.gs) into Extensions > Apps Script, run it once to allow access, then add a daily time-driven trigger. It reads an `Invoices` sheet whose Status column says `Overdue` and emails you invoice number, client, balance and days overdue. No paid automation tool needed.

Comparison with Zapier Free and Make Free: [Overdue invoice reminders on free plans](https://iridescent0.gumroad.com/p/overdue-invoice-reminders-on-free-plans-google-sheets-script-vs-zapier-free-vs-make-free-nov-2026?utm_source=github&utm_medium=readme&utm_campaign=apps_script)

## 3. Formulas

See [`formulas/invoice-tracker-formulas.md`](formulas/invoice-tracker-formulas.md) for balance, status (Paid / Overdue / Part paid / Open), days overdue, client-name lookup that survives typos, real hourly rate per project, and the two most common reasons a total is wrong.

## Templates (optional)

- [Free Overdue Invoice Tracker](https://iridescent0.gumroad.com/l/knqzkc?utm_source=github&utm_medium=readme&utm_campaign=free_tracker) — the invoice columns above, ready for Google Sheets and Excel (free download)
- [Freelancer Business Toolkit](https://iridescent0.gumroad.com/l/whrmsu?utm_source=github&utm_medium=readme&utm_campaign=toolkit) ($12) — clients, projects, invoices, income & expenses and a profit dashboard in one workbook

Disclosure: the templates above are ours. Everything in this repository is free to use under the MIT license.
