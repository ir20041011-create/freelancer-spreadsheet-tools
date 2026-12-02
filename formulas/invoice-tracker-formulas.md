# Invoice tracker and project formulas (Google Sheets & Excel)

Layout used below — Invoices tab, one row per invoice from row 4:
A Invoice # · B Client ID · C Project ID · D Issue date · E Due date · F Amount · G Paid date · H Paid amount · I Client name · J Balance · K Status · L Days overdue

## Balance — what is still owed
```
=IF($F4="","",$F4-N($H4))
```
N() treats an empty paid amount as 0, so part payments show the remainder.

## Status — Paid / Overdue / Part paid / Open
```
=IF($F4="","",IF(J4<=0,"Paid",IF(AND($E4<>"",$E4<TODAY()),"Overdue",IF(N($H4)>0,"Part paid","Open"))))
```
A fully paid invoice is Paid even if it was paid late; anything past due with a balance is Overdue.

## Days overdue
```
=IF(K4="Overdue",TODAY()-$E4,"")
```

## Client name from a short client ID
```
=IF($B4="","",IFERROR(INDEX(Clients!$B:$B,MATCH($B4,Clients!$A:$A,0)),"Unknown client ID"))
```
Typing IDs instead of names stops "Acme" and "Acme " (trailing space) becoming two clients; a typo shows "Unknown client ID".

## Real hourly rate per project (Projects tab: G Fee, I Actual hours)
```
=IF(OR($G4="",$I4="",$I4=0),"",$G4/$I4)
```
Guide: [How to calculate your real hourly rate as a freelancer](https://iridescent0.gumroad.com/p/how-to-calculate-your-real-hourly-rate-as-a-freelancer-google-sheets-formula?utm_source=github&utm_medium=formulas&utm_campaign=hourly)

## Why a total is wrong
1. **Numbers stored as text** — SUM skips them silently. Check `=COUNTA(F4:F100)` vs `=COUNT(F4:F100)`; fix with `=VALUE(SUBSTITUTE(F4,",",""))`.
2. **#N/A from VLOOKUP** — usually a trailing space or a number stored as text. Fix with `=VLOOKUP(TRIM(B4),Rates!$A:$B,2,FALSE)`.
3. **IFERROR(…,0) hides real gaps** — return a visible marker such as `IFNA(…,"CHECK")` instead.

Guide with a worked example: [Why your Google Sheets total is wrong](https://iridescent0.gumroad.com/p/why-your-google-sheets-total-is-wrong-n-a-from-vlookup-and-numbers-stored-as-text?utm_source=github&utm_medium=formulas&utm_campaign=sheets_na)
