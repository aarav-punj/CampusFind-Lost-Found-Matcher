# Module 4: Mark Returned, Statistics, TXT Report, Chart

Run from the project folder with the 12-record items.csv.

| No. | Test | Input | Expected output | Actual output | Result |
|---|---|---|---|---|---|
| 1 | Mark returned | Option 7: LOST 1, FOUND 5 | "Great! 'black wallet' is marked as returned." | | |
| 2 | Mark returned with a FOUND item first | Option 7: FOUND 5, then LOST 1 | "First number must be a LOST item and second a FOUND item." | | |
| 3 | Mark returned on an already returned item | Option 7: LOST 8, FOUND 9 | "One of these items is already returned." | | |
| 4 | Mark returned with a wrong number | Option 7: LOST 99 | "No item with that report number." | | |
| 5 | Statistics after returning | Option 8 (after test 1) | Recovery rate 33% (2 of 6) | | |
| 6 | Statistics with most common place | Option 8 | "Most items are lost at: library (3 reports)" | | |
| 7 | Export TXT report | Option 9 | "Report saved as report.txt" and report.txt created | | |
| 8 | Chart | Option 10 | "Chart saved as losses_by_place.png" and the chart window opens | | |
