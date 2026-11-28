"""
CampusFind - Smart Lost & Found Matcher        (Final version - Milestone 2)
Course : Computational Thinking and Programming (2026CSAE100), Bennett University
Team   : Aarav Punj, Devansh Jha, Pankaj Biswal, Shobhit Pandey, Pooja Jakhar

Students report lost and found items. The program gives every lost/found pair a
match score out of 100 and shows the best matches first.
All data is stored in the file items.csv (same folder as this program).
"""
import csv
from datetime import datetime

FILE = "items.csv"
FIELDS = ["id", "kind", "item", "category", "color", "location", "date", "keywords", "status"]
MIN_SCORE = 40       # below this score a pair is not shown as a match
STRONG_SCORE = 70    # this score or more = STRONG match


# =====================================================================
# MODULE 2 : storage and viewing (load, save, view, search)
# =====================================================================
def load_items():
    """Read items.csv into a list of dictionaries. Damaged rows are skipped."""
    items = []
    try:
        with open(FILE, newline="") as f:
            for row in csv.DictReader(f):
                try:
                    for field in FIELDS[:8]:          # every column must have a value
                        if row[field] is None:
                            raise ValueError
                    row["id"] = int(row["id"])
                    datetime.strptime(row["date"], "%Y-%m-%d")
                    if row["kind"] not in ("lost", "found"):
                        raise ValueError
                    row["status"] = row.get("status") or "open"
                    items.append(row)
                except (ValueError, KeyError):
                    print("  Skipped one damaged row in", FILE)
    except FileNotFoundError:
        save_items(items)                             # first run: create file with header
    return items


def save_items(items):
    """Write the whole list back to items.csv."""
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(items)


def print_table(rows):
    if not rows:
        print("  Nothing to show.")
        return
    print(f"\n{'ID':<4}{'Type':<7}{'Item':<24}{'Location':<16}{'Date':<12}Status")
    print("-" * 70)
    for i in rows:
        print(f"{i['id']:<4}{i['kind']:<7}{i['item'][:22]:<24}{i['location'][:14]:<16}{i['date']:<12}{i['status']}")


def view_items(items):
    which = input("Show which items? (all / lost / found): ").strip().lower()
    if which in ("lost", "found"):
        rows = [i for i in items if i["kind"] == which]
    else:
        rows = items
    print_table(rows)


def search_items(items):
    word = ask_text("Search word (name, category, colour, place or keyword): ").lower()
    rows = []
    for i in items:
        text = " ".join([i["item"], i["category"], i["color"], i["location"], i["keywords"]]).lower()
        if word in text:
            rows.append(i)
    print_table(rows)


# =====================================================================
# Input helpers (all input checking is here)
# =====================================================================
def ask_text(prompt):
    """Keep asking until the user types something."""
    text = ""
    while text == "":
        text = input(prompt).strip()
        if text == "":
            print("  This cannot be empty.")
    return text


def ask_date(prompt, allow_blank=False):
    """Ask for a date as YYYY-MM-DD. Rejects wrong format and future dates."""
    while True:
        text = input(prompt).strip()
        if text == "" and allow_blank:
            return ""
        try:
            day = datetime.strptime(text, "%Y-%m-%d")
        except ValueError:
            print("  Wrong format. Example: 2026-09-25")
            continue
        if day > datetime.now():
            print("  Date cannot be in the future.")
        else:
            return day.strftime("%Y-%m-%d")


def ask_item(items, prompt):
    """Ask for a report number and return that item (or None if invalid)."""
    try:
        number = int(input(prompt))
    except ValueError:
        print("  Report number must be a number.")
        return None
    for item in items:
        if item["id"] == number:
            return item
    print("  No item with that report number.")
    return None


# =====================================================================
# MODULE 1 : report an item
# =====================================================================
def report_item(items):
    kind = ""
    while kind not in ("lost", "found"):
        kind = input("Is the item lost or found? (lost/found): ").strip().lower()
    name = ask_text("Item name (e.g. Black wallet): ")
    category = ask_text("Category (wallet, bottle, electronics ...): ").lower()
    color = ask_text("Main colour: ").lower()
    location = ask_text("Location (library, cafeteria, hostel ...): ").lower()
    date = ask_date("Date (YYYY-MM-DD): ")
    keywords = input("Keywords (brand, marks ... separated by spaces): ").strip().lower()

    new_id = max([i["id"] for i in items], default=0) + 1
    items.append({"id": new_id, "kind": kind, "item": name, "category": category,
                  "color": color, "location": location, "date": date,
                  "keywords": keywords, "status": "open"})
    save_items(items)
    print(f"  Saved! Report number {new_id}.")


# =====================================================================
# MODULE 3 : the smart matching engine (score out of 100)
# =====================================================================
def get_matches(items):
    """Compare every OPEN lost item with every OPEN found item. Best score first."""
    results = []
    for lost in items:
        if lost["kind"] != "lost" or lost["status"] != "open":
            continue
        for found in items:
            if found["kind"] != "found" or found["status"] != "open":
                continue
            score = 0
            reasons = []
            if lost["category"] == found["category"]:
                score += 30
                reasons.append("same category")
            if lost["color"] == found["color"]:
                score += 20
                reasons.append("same colour")
            if lost["location"] == found["location"]:
                score += 20
                reasons.append("same place")

            gap = (datetime.strptime(found["date"], "%Y-%m-%d") -
                   datetime.strptime(lost["date"], "%Y-%m-%d")).days
            if 0 <= gap <= 3:
                score += 15
                reasons.append("found within 3 days")
            elif 3 < gap <= 7:
                score += 8
                reasons.append("found within 7 days")

            common = set(lost["keywords"].split()) & set(found["keywords"].split())
            all_words = set(lost["keywords"].split()) | set(found["keywords"].split())
            if common:
                score += round(15 * len(common) / len(all_words))
                reasons.append(str(len(common)) + " common keyword(s)")

            if score >= MIN_SCORE:
                results.append((score, lost["id"], lost["item"], found["id"], found["item"], ", ".join(reasons)))

    results.sort(reverse=True)                        # highest score first
    return results


def find_matches(items):
    results = get_matches(items)
    if not results:
        print("  No matches found.")
        return
    print("\n=== POSSIBLE MATCHES (best first) ===")
    for score, lost_id, lost_name, found_id, found_name, reasons in results:
        level = "STRONG" if score >= STRONG_SCORE else "POSSIBLE"
        print(f"\n  LOST #{lost_id} {lost_name}  <->  FOUND #{found_id} {found_name}")
        print(f"    Score: {score}/100 [{level}]")
        print(f"    Why: {reasons}")


# =====================================================================
# MODULE 2 (continued) : edit and delete a report
# =====================================================================
def edit_item(items):
    item = ask_item(items, "Report number to edit: ")
    if item is None:
        return
    print("  Press Enter to keep the old value.")
    for field in ["item", "category", "color", "location", "keywords"]:
        new = input(f"  {field} [{item[field]}]: ").strip()
        if new != "":
            item[field] = new if field == "item" else new.lower()
    new_date = ask_date(f"  date [{item['date']}]: ", allow_blank=True)
    if new_date != "":
        item["date"] = new_date
    save_items(items)
    print("  Updated.")


def delete_item(items):
    item = ask_item(items, "Report number to delete: ")
    if item is None:
        return
    sure = input(f"  Delete '{item['item']}'? (y/n): ").strip().lower()
    if sure == "y":
        items.remove(item)
        save_items(items)
        print("  Deleted.")
    else:
        print("  Cancelled.")


# =====================================================================
# MODULE 4 : mark returned, statistics, TXT report, chart
# =====================================================================
def mark_returned(items):
    lost = ask_item(items, "LOST report number: ")
    if lost is None:
        return
    found = ask_item(items, "FOUND report number: ")
    if found is None:
        return
    if lost["kind"] != "lost" or found["kind"] != "found":
        print("  First number must be a LOST item and second a FOUND item.")
    elif lost["status"] != "open" or found["status"] != "open":
        print("  One of these items is already returned.")
    else:
        lost["status"] = "returned"
        found["status"] = "returned"
        save_items(items)
        print(f"  Great! '{lost['item']}' is marked as returned.")


def get_stats(items):
    """Count things and return the results in a dictionary."""
    lost_all = [i for i in items if i["kind"] == "lost"]
    found_all = [i for i in items if i["kind"] == "found"]
    returned = [i for i in lost_all if i["status"] == "returned"]
    places = {}
    for i in lost_all:
        places[i["location"]] = places.get(i["location"], 0) + 1
    rate = len(returned) * 100 / len(lost_all) if lost_all else 0
    return {"lost": len(lost_all), "found": len(found_all), "returned": len(returned),
            "open_lost": len(lost_all) - len(returned), "rate": rate, "places": places}


def show_stats(items):
    s = get_stats(items)
    if s["lost"] + s["found"] == 0:
        print("  No data yet.")
        return
    print("\n=== STATISTICS ===")
    print(f"Lost reports : {s['lost']}   (still open: {s['open_lost']})")
    print(f"Found reports: {s['found']}")
    print(f"Recovery rate: {s['rate']:.0f}%  ({s['returned']} of {s['lost']} lost items returned)")
    if s["places"]:
        top = max(s["places"], key=s["places"].get)
        print(f"Most items are lost at: {top} ({s['places'][top]} reports)")


def export_report(items):
    s = get_stats(items)
    lines = ["CAMPUSFIND REPORT", "Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M"), "",
             f"Lost reports: {s['lost']} (open: {s['open_lost']})", f"Found reports: {s['found']}",
             f"Recovery rate: {s['rate']:.0f}%", "", "LOST ITEMS BY PLACE"]
    for place, count in s["places"].items():
        lines.append(f"  {place}: {count}")
    lines += ["", "POSSIBLE MATCHES (open items)"]
    results = get_matches(items)
    if not results:
        lines.append("  none")
    for score, lost_id, lost_name, found_id, found_name, reasons in results:
        lines.append(f"  {score}/100  LOST #{lost_id} {lost_name} <-> FOUND #{found_id} {found_name}  ({reasons})")
    lines += ["", "ALL ITEMS"]
    for i in items:
        lines.append(f"  #{i['id']} {i['kind']:<6} {i['item']} | {i['location']} | {i['date']} | {i['status']}")
    with open("report.txt", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("  Report saved as report.txt")


def show_chart(items):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("  Matplotlib is not installed. Run:  pip install matplotlib")
        return
    places = get_stats(items)["places"]
    if not places:
        print("  No lost reports to draw.")
        return
    plt.bar(list(places.keys()), list(places.values()), color="teal")
    plt.yticks(range(0, max(places.values()) + 1))      # whole numbers only
    plt.title("Lost items by place")
    plt.xlabel("Place")
    plt.ylabel("Number of lost reports")
    plt.tight_layout()
    plt.savefig("losses_by_place.png")
    print("  Chart saved as losses_by_place.png")
    plt.show()


# =====================================================================
# Main menu
# =====================================================================
def main():
    items = load_items()
    while True:
        print("\n=== CampusFind: Lost & Found Matcher ===")
        print("1. Report item        2. View items         3. Search items")
        print("4. Find matches       5. Edit item          6. Delete item")
        print("7. Mark returned      8. Statistics         9. Export TXT report")
        print("10. Show chart        11. Exit")
        choice = input("Enter choice (1-11): ").strip()
        if choice == "1":
            report_item(items)
        elif choice == "2":
            view_items(items)
        elif choice == "3":
            search_items(items)
        elif choice == "4":
            find_matches(items)
        elif choice == "5":
            edit_item(items)
        elif choice == "6":
            delete_item(items)
        elif choice == "7":
            mark_returned(items)
        elif choice == "8":
            show_stats(items)
        elif choice == "9":
            export_report(items)
        elif choice == "10":
            show_chart(items)
        elif choice == "11":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice. Enter a number from 1 to 11.")


if __name__ == "__main__":
    main()
