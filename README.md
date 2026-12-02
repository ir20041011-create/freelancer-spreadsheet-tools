# Freelancer spreadsheet tools: merge CSV files, remove duplicates, track unpaid invoices, fix #N/A

Small, free tools for freelancers and small businesses who run their admin in Google Sheets or Excel. Each one solves one recurring problem and can be copied as-is.

**Common searches this answers**
- How to combine multiple CSV files into one Excel file and remove duplicates
- Google Sheets VLOOKUP returns #N/A even though the value is there
- Google Sheets / Excel SUM not adding up (numbers stored as text)
- Free invoice tracker spreadsheet: who still owes me money, days overdue
- Automatic email reminder for overdue invoices in Google Sheets (no Zapier)
- How to calculate my real hourly rate as a freelancer

Questions? Ask in [Discussions](https://github.com/ir20041011-create/freelancer-spreadsheet-tools/discussions) (FAQ: [#N/A](https://github.com/ir20041011-create/freelancer-spreadsheet-tools/discussions/2) · [SUM too low](https://github.com/ir20041011-create/freelancer-spreadsheet-tools/discussions/3) · [merging CSV](https://github.com/ir20041011-create/freelancer-spreadsheet-tools/discussions/4)). Found a bug? [Open an issue](https://github.com/ir20041011-create/freelancer-spreadsheet-tools/issues/new/choose).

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

![Example: 3 messy CSV exports reconciled into clean rows, removed duplicates and rows to review](docs/csv-cleanup-example.png)

*Numbers from our own test files, not client data.*

## 2. Daily email of overdue invoices (Google Apps Script)

Paste [`overdue_summary.gs`](apps-script/overdue_summary.gs) into Extensions > Apps Script, run it once to allow access, then add a daily time-driven trigger. It reads an `Invoices` sheet whose Status column says `Overdue` and emails you invoice number, client, balance and days overdue. No paid automation tool needed.

Comparison with Zapier Free and Make Free: [Overdue invoice reminders on free plans](https://iridescent0.gumroad.com/p/overdue-invoice-reminders-on-free-plans-google-sheets-script-vs-zapier-free-vs-make-free-nov-2026?utm_source=github&utm_medium=readme&utm_campaign=apps_script)

## 3. Formulas

See [`formulas/invoice-tracker-formulas.md`](formulas/invoice-tracker-formulas.md) for balance, status (Paid / Overdue / Part paid / Open), days overdue, client-name lookup that survives typos, real hourly rate per project, and the two most common reasons a total is wrong.

![Example: a broken sheet (#N/A, total 2,040) and the fixed sheet (5,540 / 5,085) checked against an independent calculation](docs/sheets-fix-example.png)

## Templates (optional)

- [Free Overdue Invoice Tracker](https://iridescent0.gumroad.com/l/knqzkc?utm_source=github&utm_medium=readme&utm_campaign=free_tracker) — the invoice columns above, ready for Google Sheets and Excel (free download)
- [Freelancer Business Toolkit](https://iridescent0.gumroad.com/l/whrmsu?utm_source=github&utm_medium=readme&utm_campaign=toolkit) ($12) — clients, projects, invoices, income & expenses and a profit dashboard in one workbook

## Rather have it done for you? (fixed price, no subscription)

| If this is you | Service |
|---|---|
| Your own sheet shows #N/A, wrong totals or a broken report | [Google Sheets fix — $39](https://iridescent0.gumroad.com/l/znveazj?utm_source=github&utm_medium=readme&utm_campaign=svc_fix): up to 3 broken formulas or reports fixed in 3 business days, each fix checked against an independent calculation |
| You get messy CSV/Excel exports every month | [CSV & Excel cleanup — $49](https://iridescent0.gumroad.com/l/vawtqo?utm_source=github&utm_medium=readme&utm_campaign=svc_csv): up to 5 files merged into one clean table, every removed or flagged row listed, plus a script adapted to your columns |
| You are not sure what to automate first | [AI Workflow Audit — $149](https://iridescent0.gumroad.com/l/yybbkm?utm_source=github&utm_medium=readme&utm_campaign=svc_audit): a written report on which steps of your recurring admin are worth automating and how |

We have no client reviews yet; the work is done with AI tools and checked before it is sent.

Disclosure: the templates and services above are ours. Everything in this repository is free to use under the MIT license.
