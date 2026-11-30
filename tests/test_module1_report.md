# Module 1: Report Item and Input Checks

Run from the project folder with the 12-record items.csv.

| No. | Test | Input | Expected output | Actual output | Result |
|---|---|---|---|---|---|
| 1 | Valid lost report | Option 1: lost, name, category, colour, location, valid date, keywords | "Saved! Report number 13." | | |
| 2 | Wrong kind | Option 1: type "missing" then "lost" | Asks again until lost or found is typed | | |
| 3 | Empty item name | Option 1: press Enter for the name, then type a name | "This cannot be empty." then asks again | | |
| 4 | Empty category | Option 1: press Enter for the category | "This cannot be empty." then asks again | | |
| 5 | Wrong date format | Option 1: date 25-09-2026, then 2026-09-25 | "Wrong format. Example: 2026-09-25" then accepts | | |
| 6 | Future date | Option 1: date 2099-01-01, then a valid date | "Date cannot be in the future." then asks again | | |
| 7 | Keywords are optional | Option 1: press Enter for keywords | Report saved with empty keywords | | |
| 8 | Invalid menu choice | Main menu: type 12 | "Invalid choice. Enter a number from 1 to 11." | | |
