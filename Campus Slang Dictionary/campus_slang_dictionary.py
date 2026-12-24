
# ==========================================================
# PROJECT: CAMPUS SLANG DICTIONARY
# TASK: 4 - PYTHON PROGRAMMING INTERNSHIP
# ==========================================================


# ==========================================================
# SECTION 1: IMPORT REQUIRED MODULES
# ==========================================================

import json
from pathlib import Path


# ==========================================================
# SECTION 2: FILE LOCATION AND STARTER DICTIONARY
# ==========================================================

# Location of the file where dictionary data will be saved.

DATA_FILE = Path(__file__).with_name("campus_slang.json")


# Default slang terms provided when no saved file exists.

starter_dictionary = {
    "Bunk": "To skip a class or lecture.",
    "Proxy": "When someone marks attendance for another student.",
    "Cram": "To study a lot of information in a short time.",
    "All-nighter": "Staying awake all night to study.",
    "Freshers": "Students who have recently joined college."
}


# ==========================================================
# SECTION 3: LOAD DICTIONARY FROM FILE
# ==========================================================

def load_dictionary():
    """Load saved slang terms from the JSON file."""

    try:

        with open(DATA_FILE, "r", encoding="utf-8") as file:

            data = json.load(file)

            # Check whether the saved data is valid.

            if isinstance(data, dict) and all(
                isinstance(key, str) and isinstance(value, str)
                for key, value in data.items()
            ):

                return data

            print("Invalid dictionary data. Loading starter terms.")

            return starter_dictionary.copy()

    except FileNotFoundError:

        return starter_dictionary.copy()

    except (json.JSONDecodeError, OSError):

        print("Could not read saved data. Loading starter terms.")

        return starter_dictionary.copy()


# ==========================================================
# SECTION 4: SAVE DICTIONARY TO FILE
# ==========================================================

def save_dictionary(dictionary):
    """Save dictionary data permanently in a JSON file."""

    try:

        with open(DATA_FILE, "w", encoding="utf-8") as file:

            json.dump(
                dictionary,
                file,
                indent=4,
                ensure_ascii=False
            )

        return True

    except OSError:

        print("Error! Could not save the dictionary.")

        return False


# ==========================================================
# SECTION 5: FIND A TERM (CASE-INSENSITIVE)
# ==========================================================

def find_term(dictionary, search_term):
    """Find a term without considering uppercase or lowercase."""

    for term in dictionary:

        if term.casefold() == search_term.casefold():

            return term

    return None


# ==========================================================
# SECTION 6: SEARCH FOR A SLANG TERM
# ==========================================================

def search_term(dictionary):
    """Search for a term and suggest similar entries."""

    term = input("\nEnter the slang term to search: ").strip()

    if not term:

        print("Please enter a valid term.")

        return

    existing_term = find_term(dictionary, term)

    if existing_term is not None:

        print("\nTerm found!")

        print(f"Term: {existing_term}")
        print(f"Meaning: {dictionary[existing_term]}")

    else:

        print("\nSorry! This term was not found.")

        # Find terms containing the searched text.

        suggestions = [
            word for word in dictionary
            if term.casefold() in word.casefold()
        ]

        if suggestions:

            print("\nSimilar terms you might be looking for:")

            for word in sorted(suggestions, key=str.casefold):

                print(f"- {word}")

        else:

            print("No similar terms found.")


# ==========================================================
# SECTION 7: ADD A NEW SLANG TERM
# ==========================================================

def add_term(dictionary):
    """Add a new slang term and its meaning."""

    term = input("\nEnter the new slang term: ").strip()

    if not term:

        print("Term cannot be empty.")

        return

    # Check for duplicate terms.

    existing_term = find_term(dictionary, term)

    if existing_term is not None:

        print("This term already exists!")

        return

    meaning = input("Enter its meaning: ").strip()

    if not meaning:

        print("Meaning cannot be empty.")

        return

    # Add the new entry.

    dictionary[term] = meaning

    if save_dictionary(dictionary):

        print(f"'{term}' added successfully!")

    else:

        # Undo the change if saving fails.

        del dictionary[term]


# ==========================================================
# SECTION 8: EDIT AN EXISTING SLANG TERM
# ==========================================================

def edit_term(dictionary):
    """Edit both the slang term and its meaning."""

    term = input("\nEnter the term you want to edit: ").strip()

    existing_term = find_term(dictionary, term)

    if existing_term is None:

        print("Term not found!")

        return

    print("\nCurrent details:")

    print(f"Term: {existing_term}")
    print(f"Meaning: {dictionary[existing_term]}")

    # Allow the user to change the term name.

    new_term = input(
        "\nEnter the new term (press Enter to keep current): "
    ).strip()

    # Allow the user to change the meaning.

    new_meaning = input(
        "Enter the new meaning (press Enter to keep current): "
    ).strip()

    # Keep the old values if the user presses Enter.

    if not new_term:

        new_term = existing_term

    if not new_meaning:

        new_meaning = dictionary[existing_term]

    # Check whether the new term already exists.

    duplicate_term = find_term(dictionary, new_term)

    if (
        duplicate_term is not None
        and duplicate_term != existing_term
    ):

        print("This new term already exists!")

        return

    # Store old values in case saving fails.

    old_meaning = dictionary[existing_term]

    # Update the dictionary.

    del dictionary[existing_term]

    dictionary[new_term] = new_meaning

    if save_dictionary(dictionary):

        print("\nSlang term updated successfully!")

    else:

        # Restore the original entry if saving fails.

        del dictionary[new_term]

        dictionary[existing_term] = old_meaning


# ==========================================================
# SECTION 9: DELETE A SLANG TERM
# ==========================================================

def delete_term(dictionary):
    """Delete an existing slang term."""

    term = input("\nEnter the term you want to delete: ").strip()

    existing_term = find_term(dictionary, term)

    if existing_term is None:

        print("Term not found!")

        return

    confirmation = input(
        f"Are you sure you want to delete '{existing_term}'? (yes/no): "
    ).strip().casefold()

    if confirmation == "yes":

        # Keep the old meaning in case saving fails.

        old_meaning = dictionary[existing_term]

        del dictionary[existing_term]

        if save_dictionary(dictionary):

            print(f"'{existing_term}' deleted successfully!")

        else:

            # Restore the entry if saving fails.

            dictionary[existing_term] = old_meaning

    else:

        print("Deletion cancelled.")


# ==========================================================
# SECTION 10: DISPLAY ALL SLANG TERMS
# ==========================================================

def display_all(dictionary):
    """Display all stored slang terms alphabetically."""

    print("\n================================")
    print("       CAMPUS SLANG LIST")
    print("================================")

    if not dictionary:

        print("The dictionary is currently empty.")

        return

    # Display terms in alphabetical order.

    for term in sorted(dictionary, key=str.casefold):

        print(f"\nTerm: {term}")
        print(f"Meaning: {dictionary[term]}")

    print("\n================================")

    print(f"Total terms: {len(dictionary)}")

    print("================================")


# ==========================================================
# SECTION 11: MAIN PROGRAM
# ==========================================================

def main():
    """Run the complete Campus Slang Dictionary."""

    dictionary = load_dictionary()

    print("================================")
    print("   CAMPUS SLANG DICTIONARY")
    print("================================")

    while True:

        print("\nChoose an option:")

        print("1. Search for a slang term")
        print("2. Add a new slang term")
        print("3. Edit an existing term")
        print("4. Delete a slang term")
        print("5. Display all terms")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        # Handle the selected menu option.

        if choice == "1":

            search_term(dictionary)

        elif choice == "2":

            add_term(dictionary)

        elif choice == "3":

            edit_term(dictionary)

        elif choice == "4":

            delete_term(dictionary)

        elif choice == "5":

            display_all(dictionary)

        elif choice == "6":

            print("\nThank you for using Campus Slang Dictionary!")

            print("Goodbye!")

            break

        else:

            print("Invalid choice! Please enter a number between 1 and 6.")


# ==========================================================
# SECTION 12: START THE PROGRAM
# ==========================================================

if __name__ == "__main__":

    main()
