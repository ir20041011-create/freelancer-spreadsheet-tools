"""Merge every CSV in a folder, remove duplicates by a key column, and move unreadable rows to a review sheet.
Usage: python clean_csv.py <folder> <out.xlsx> --key order_id [--amount amount] [--date date]
Prints a JSON check: rows_in == clean + duplicates_removed + needs_review."""
import argparse, glob, json, os
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("folder"); ap.add_argument("out")
ap.add_argument("--key", required=True)
ap.add_argument("--amount", default="amount"); ap.add_argument("--date", default="date")
a = ap.parse_args()

frames = []
for f in sorted(glob.glob(os.path.join(a.folder, "*.csv"))):
    d = pd.read_csv(f, dtype=str, encoding="utf-8-sig")
    d["source_file"] = os.path.basename(f)
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
rows_in = len(df)
df.columns = [c.strip().lower() for c in df.columns]
for c in df.columns:
    df[c] = df[c].astype(str).str.strip()

amt = pd.to_numeric(df[a.amount].str.replace(",", "", regex=False), errors="coerce")
dt = pd.to_datetime(df[a.date], errors="coerce", format="mixed")
bad = amt.isna() | dt.isna()
review, ok = df[bad].copy(), df[~bad].copy()
ok[a.amount] = amt[ok.index]
ok[a.date] = dt[ok.index].dt.strftime("%Y-%m-%d")
dup = ok.duplicated(subset=[a.key], keep="first")
dups, clean = ok[dup], ok[~dup]

with pd.ExcelWriter(a.out) as w:
    clean.to_excel(w, sheet_name="Clean", index=False)
    dups.to_excel(w, sheet_name="Removed duplicates", index=False)
    review.to_excel(w, sheet_name="Needs review", index=False)

print(json.dumps({"rows_in": rows_in, "clean": len(clean), "duplicates_removed": len(dups),
                  "needs_review": len(review),
                  "reconciled": rows_in == len(clean) + len(dups) + len(review)}))
