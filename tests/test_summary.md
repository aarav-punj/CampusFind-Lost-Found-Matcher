# CampusFind: Test Summary

Tested with the 12 sample records in `items.csv` and the main menu. Tests that need extra entries (tests 2, 3 and 5) use temporary records that are removed afterwards, so `items.csv` keeps its 12 records.

| No. | Test | Input | Expected output | Actual output | Result |
|---|---|---|---|---|---|
| 1 | Find matches on the sample data | Option 4 | Black wallet pair listed first, STRONG | LOST #1 black wallet <-> FOUND #5 black leather wallet: 96/100 [STRONG] | Pass |
| 2 | Date boundary | Found 3 days after loss, then 4 days (temporary records) | Date points 15, then 8 | Total 100, then 93 | Pass |
| 3 | Found before it was lost | Found 1 day before loss (temporary record) | No date points | Score 85 (date rule skipped) | Pass |
| 4 | Invalid date format | 25-09-2026 | Ask again | "Wrong format. Example: 2026-09-25" | Pass |
| 5 | Threshold boundary | Pair scoring exactly 40 and pair scoring 38 (temporary records) | 40 shown, 38 hidden | Only the 40 pair appears | Pass |
| 6 | Mark returned and statistics | Option 7: LOST #1 and FOUND #5, then option 8 | Both returned; recovery rate rises | Marked as returned; recovery rate 33% (2 of 6) | Pass |
| 7 | Future date | 2099-01-01 | Ask again | "Date cannot be in the future." | Pass |
| 8 | Empty item name and invalid menu choice | Empty name; menu choice 12 | Ask again / error message | "This cannot be empty." / "Invalid choice. Enter a number from 1 to 11." | Pass |
| 9 | Mark returned with a FOUND item first | Option 7: FOUND item as the first number | Error message, no change | "First number must be a LOST item and second a FOUND item." | Pass |
| 10 | Delete, then add a new report | Option 6: delete report 9, then option 1 | New number is not repeated | "Deleted." then new report number 13 | Pass |
| 11 | Damaged row in items.csv | Row with a wrong date | Row skipped, program continues | "Skipped one damaged row" and the menu works | Pass |

Result: 11 of 11 passed.
