
# ==========================================================
# PROJECT: DIGITAL DIARY
# TASK: 5 - PYTHON PROGRAMMING INTERNSHIP
# ==========================================================


# ==========================================================
# SECTION 1: IMPORT REQUIRED MODULES
# ==========================================================

import json
from pathlib import Path
from datetime import date, datetime


# ==========================================================
# SECTION 2: FILE LOCATION
# ==========================================================

DATA_FILE = Path(__file__).with_name("diary.txt")


# ==========================================================
# SECTION 3: LOAD DIARY ENTRIES
# ==========================================================

def load_entries():
    """Load previously saved diary entries."""

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            entries = json.load(file)

            if isinstance(entries, list):
                return entries

            print("Invalid diary data. Starting with an empty diary.")
            return []

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, OSError):
        print("Could not read diary file. Starting with an empty diary.")
        return []


# ==========================================================
# SECTION 4: SAVE DIARY ENTRIES
# ==========================================================

def save_entries(entries):
    """Save diary entries permanently."""

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(entries, file, indent=4, ensure_ascii=False)

        return True

    except OSError:
        print("Error! Could not save diary entries.")
        return False


# ==========================================================
# SECTION 5: GENERATE ENTRY ID
# ==========================================================

def generate_entry_id(entries):
    """Generate a unique ID for every diary entry."""

    existing_ids = [
        entry["id"]
        for entry in entries
        if isinstance(entry, dict)
        and isinstance(entry.get("id"), int)
    ]

    if not existing_ids:
        return 1

    return max(existing_ids) + 1


# ==========================================================
# SECTION 6: WRITE A NEW DIARY ENTRY
# ==========================================================

def add_entry(entries):
    """Create and save a new diary entry."""

    print("\n================================")
    print("       NEW DIARY ENTRY")
    print("================================")

    today = date.today().isoformat()

    print(f"Today's date: {today}")

    entry_date = input(
        "Enter entry date (YYYY-MM-DD) or press Enter for today: "
    ).strip()

    if not entry_date:
        entry_date = today

    try:
        datetime.strptime(entry_date, "%Y-%m-%d")

    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    title = input("\nEnter your diary title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    print("\nWrite about your day.")

    content = input("\n").strip()

    if not content:
        print("Diary entry cannot be empty.")
        return

    new_entry = {
        "id": generate_entry_id(entries),
        "date": entry_date,
        "title": title,
        "content": content
    }

    entries.append(new_entry)

    if save_entries(entries):
        print("\nYour diary entry has been saved successfully!")
    else:
        entries.pop()


# ==========================================================
# SECTION 7: DISPLAY ALL DIARY ENTRIES
# ==========================================================

def display_entries(entries):
    """Display all saved diary entries."""

    print("\n================================")
    print("        ALL DIARY ENTRIES")
    print("================================")

    if not entries:
        print("Your diary is currently empty.")
        return

    sorted_entries = sorted(
        entries,
        key=lambda entry: (entry["date"], entry["id"]),
        reverse=True
    )

    for entry in sorted_entries:

        print("\n--------------------------------")
        print(f"Entry ID : {entry['id']}")
        print(f"Date     : {entry['date']}")
        print(f"Title    : {entry['title']}")
        print("--------------------------------")
        print(entry["content"])

    print("\n================================")
    print(f"Total entries: {len(entries)}")
    print("================================")


# ==========================================================
# SECTION 8: SEARCH DIARY ENTRIES BY KEYWORD
# ==========================================================

def search_entries(entries):
    """Search diary entries using a keyword."""

    keyword = input("\nEnter a keyword to search: ").strip()

    if not keyword:
        print("Please enter a valid keyword.")
        return

    matching_entries = []

    for entry in entries:

        if (
            keyword.casefold() in entry["title"].casefold()
            or keyword.casefold() in entry["content"].casefold()
        ):
            matching_entries.append(entry)

    if matching_entries:

        print("\nSearch results:")

        for entry in matching_entries:

            print("\n--------------------------------")
            print(f"Entry ID : {entry['id']}")
            print(f"Date     : {entry['date']}")
            print(f"Title    : {entry['title']}")
            print("--------------------------------")
            print(entry["content"])

        print(f"\nEntries found: {len(matching_entries)}")

    else:
        print("\nNo matching diary entries found.")


# ==========================================================
# SECTION 9: VIEW ENTRIES BY DATE
# ==========================================================

def view_by_date(entries):
    """Display diary entries from a particular date."""

    selected_date = input(
        "\nEnter date (YYYY-MM-DD): "
    ).strip()

    try:
        datetime.strptime(selected_date, "%Y-%m-%d")

    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    matching_entries = [
        entry for entry in entries
        if entry["date"] == selected_date
    ]

    if matching_entries:

        print(f"\nDiary entries for {selected_date}:")

        display_entries(matching_entries)

    else:
        print("\nNo diary entries found for this date.")


# ==========================================================
# SECTION 10: EDIT AN EXISTING DIARY ENTRY
# ==========================================================

def edit_entry(entries):
    """Edit the title or content of a diary entry."""

    try:
        entry_id = int(input("\nEnter the Entry ID to edit: "))

    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    selected_entry = None

    for entry in entries:

        if entry["id"] == entry_id:
            selected_entry = entry
            break

    if selected_entry is None:
        print("Diary entry not found!")
        return

    print("\nCurrent entry:")
    print(f"Title: {selected_entry['title']}")
    print(f"Content: {selected_entry['content']}")

    new_title = input(
        "\nEnter new title (press Enter to keep current): "
    ).strip()

    new_content = input(
        "Enter new content (press Enter to keep current): "
    ).strip()

    if not new_title and not new_content:
        print("No changes were made.")
        return

    old_title = selected_entry["title"]
    old_content = selected_entry["content"]

    if new_title:
        selected_entry["title"] = new_title

    if new_content:
        selected_entry["content"] = new_content

    if save_entries(entries):
        print("\nDiary entry updated successfully!")

    else:
        selected_entry["title"] = old_title
        selected_entry["content"] = old_content


# ==========================================================
# SECTION 11: DELETE A DIARY ENTRY
# ==========================================================

def delete_entry(entries):
    """Delete a selected diary entry."""

    try:
        entry_id = int(input("\nEnter the Entry ID to delete: "))

    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    selected_entry = None

    for entry in entries:

        if entry["id"] == entry_id:
            selected_entry = entry
            break

    if selected_entry is None:
        print("Diary entry not found!")
        return

    confirmation = input(
        f"Are you sure you want to delete "
        f"'{selected_entry['title']}'? (yes/no): "
    ).strip().casefold()

    if confirmation == "yes":

        entries.remove(selected_entry)

        if save_entries(entries):
            print("\nDiary entry deleted successfully!")

        else:
            entries.append(selected_entry)

    else:
        print("Deletion cancelled.")


# ==========================================================
# SECTION 12: MAIN PROGRAM
# ==========================================================

def main():
    """Run the Digital Diary application."""

    entries = load_entries()

    print("================================")
    print("          DIGITAL DIARY")
    print("================================")

    while True:

        print("\nChoose an option:")
        print("1. Write a new diary entry")
        print("2. View all diary entries")
        print("3. Search entries by keyword")
        print("4. View entries by date")
        print("5. Edit a diary entry")
        print("6. Delete a diary entry")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            add_entry(entries)

        elif choice == "2":
            display_entries(entries)

        elif choice == "3":
            search_entries(entries)

        elif choice == "4":
            view_by_date(entries)

        elif choice == "5":
            edit_entry(entries)

        elif choice == "6":
            delete_entry(entries)

        elif choice == "7":
            print("\nThank you for using Digital Diary!")
            print("Your diary entries are safely saved.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 7.")


# ==========================================================
# SECTION 13: START THE PROGRAM
# ==========================================================

if __name__ == "__main__":
    main()
