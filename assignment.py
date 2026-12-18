import json
from math import ceil


def parse_line(line):
    parts = line.replace("\n", "").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    pages_text = parts[1].strip()
    if not pages_text.isdigit():
        raise ValueError("pages must be a whole number")
    pages = int(pages_text)
    if pages < 1 or pages > 300:
        raise ValueError("pages must be from 1 to 300")
    row_entry = (name, pages)
    return row_entry


def packs_needed(pages):
    return ceil(pages / 100)


def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
        return totals_map
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline() 
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_pages = 0
    errors = []

    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            customer, pages = parse_line(line)
            totals[customer] = totals.get(customer, 0) + pages
            today_pages += pages
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")

    with open("errors.txt", "w") as file:
        for message in errors:
            file.write(message + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_pages} pages\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Pages today: {today_pages}")
    print(f"Paper packs needed: {packs_needed(today_pages)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_name = None
        top_pages = -1
        for name, pages in totals.items():
            print(f"  {name}: {pages}")
            if pages > top_pages:
                top_name = name
                top_pages = pages
        print(f"Top customer: {top_name} ({top_pages} pages)")