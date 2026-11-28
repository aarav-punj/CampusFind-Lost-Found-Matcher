# Module 2: Storage, View, Search, Edit, Delete


| No. | Test | Input | Expected output | Actual output | Result |
|---|---|---|---|---|---|
| 1 | View all items | Option 2, then "all" | 12 records shown in a table | | |
| 2 | View lost items only | Option 2, then "lost" | Only lost records shown | | |
| 3 | Search by keyword | Option 3, then "wallet" | Black wallet and black leather wallet shown | | |
| 4 | Search with no match | Option 3, then "xyz" | "Nothing to show." | | |
| 5 | Edit a field | Option 5, report 2, change colour to "red" | "Updated." and the new colour in option 2 | | |
| 6 | Edit with Enter | Option 5, report 2, press Enter on each field | Values unchanged | | |
| 7 | Edit with a wrong report number | Option 5, report 99 | "No item with that report number." | | |
| 8 | Delete with cancel | Option 6, report 12, answer "n" | "Cancelled." and the record stays | | |
| 9 | Delete a report | Option 6, report 12, answer "y" | "Deleted." and 11 records left | | |
| 10 | Storage after restart | Close and rerun the program, then option 2 | Changes from tests 5 and 9 are still there | | |
