# CampusFind: Smart Lost & Found Matcher

Python collaborative project for **Computational Thinking and Programming (2026CSAE100)**, Bennett University (Batch/Section 112/56).

## Problem
Students lose items on campus every week, but lost reports and found reports are never compared properly, so many items never reach their owners. CampusFind lets students report lost and found items and **automatically scores every lost/found pair out of 100**, showing the best matches first with the reasons.

## Features
- **Report** a lost or found item (every input is checked: empty text, date format, future dates)
- **View** all / lost / found items in a table and **search** by keyword
- **Smart matching engine**: score out of 100 with reasons (70 or more = STRONG match)
- **Edit** and **delete** reports
- **Mark returned**, **statistics** (recovery rate, most common place of loss)
- **Export a TXT report** (`report.txt`) and draw a **bar chart** of losses by place (Matplotlib)
- All data stored in `items.csv`; damaged rows are skipped instead of crashing

## How the match score works
| Rule | Points |
|---|---|
| Same category | 30 |
| Same colour | 20 |
| Same place | 20 |
| Found 0-3 days after loss (4-7 days) | 15 (8) |
| Common keywords | up to 15 |

Score 40 or more = possible match, 70 or more = strong match.

## How to run
1. Install Python 3.8 or newer.
2. (Only for the chart, option 10) install Matplotlib: `pip install matplotlib`
3. Download or clone this repository, open a terminal in the folder and run:
```
python campusfind.py
```
`items.csv` already contains 12 sample records so you can try every feature immediately.

## Project structure
```
campusfind.py     main program (all 5 modules)
items.csv         sample data (12 records)
docs/             final report (Word) and presentation (PowerPoint)
screenshots/      program screenshots, charts and flowcharts
```

## Python concepts used
Variables and data types, conditions, `while` / `for` loops, lists, dictionaries, sets, tuples, functions, CSV file handling, text file writing, exception handling (`try / except`), `csv`, `datetime` and `matplotlib`.

## Team
| Name | Enrollment No. | Module |
|---|---|---|
| Pooja Jakhar | S26CSEU3334 | Module 1: Report item and input checking |
| Aarav Punj | S26CSEU3304 | Module 2: Storage, view, search, edit, delete |
| Shobhit Pandey | S26CSEU3246 | Module 3: Matching engine |
| Pankaj Biswal | S26CSEU3318 | Module 4: Mark returned, statistics, report, chart |
| Devansh Jha | S26CSEU3323 | Module 5: Testing, report, presentation, GitHub |

## Status
Final version for Milestone 2: all five modules complete and tested.
