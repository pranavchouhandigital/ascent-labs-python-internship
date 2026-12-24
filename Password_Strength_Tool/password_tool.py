
# ==========================================================
# PROJECT: PASSWORD STRENGTH CHECKER & GENERATOR
# TASK: 7 - PYTHON PROGRAMMING INTERNSHIP
# ==========================================================


# ==========================================================
# SECTION 1: IMPORT REQUIRED MODULES
# ==========================================================

import secrets
import string


# ==========================================================
# SECTION 2: CHARACTER SETS AND SETTINGS
# ==========================================================

LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = string.punctuation

CONFUSING_CHARACTERS = "O0Il1"


# ==========================================================
# SECTION 3: CHECK PASSWORD STRENGTH
# ==========================================================

def check_password_strength(password):
    """Calculate a numerical password strength score."""

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Consider using at least 12 characters.")

    if len(password) >= 16:
        score += 1
    else:
        suggestions.append("Longer passwords are generally safer.")

    # Check character variety
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    return score, suggestions


# ==========================================================
# SECTION 4: DISPLAY PASSWORD STRENGTH
# ==========================================================

def display_password_strength(password):
    """Display the password score and strength rating."""

    if not password:
        print("Password cannot be empty.")
        return

    score, suggestions = check_password_strength(password)

    print("\n================================")
    print("       PASSWORD ANALYSIS")
    print("================================")

    print(f"Password length : {len(password)}")
    print(f"Strength score  : {score}/7")

    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Moderate"
    elif score <= 6:
        rating = "Strong"
    else:
        rating = "Very Strong"

    print(f"Strength rating : {rating}")

    print("\nSuggestions:")

    if suggestions:
        for suggestion in suggestions:
            print(f"- {suggestion}")
    else:
        print("Excellent! Your password meets all the checks.")

    print("================================")


# ==========================================================
# SECTION 5: GENERATE A SECURE PASSWORD
# ==========================================================

def generate_password():
    """Generate a secure password using selected character types."""

    print("\n================================")
    print("       PASSWORD GENERATOR")
    print("================================")

    # Ask for password length
    while True:

        length_input = input(
            "\nEnter password length (8-128): "
        ).strip()

        try:
            length = int(length_input)

            if 8 <= length <= 128:
                break

            print("Please choose a length between 8 and 128.")

        except ValueError:
            print("Please enter a valid whole number.")

    # Ask which character types to include
    print("\nChoose character types:")
    print("1. Lowercase letters")
    print("2. Uppercase letters")
    print("3. Numbers")
    print("4. Symbols")

    while True:

        choices = input(
            "\nEnter choices separated by commas (example: 1,2,3,4): "
        ).strip()

        selected_choices = [
            choice.strip() for choice in choices.split(",")
        ]

        valid_choices = {"1", "2", "3", "4"}

        if (
            selected_choices
            and all(choice in valid_choices for choice in selected_choices)
            and len(set(selected_choices)) == len(selected_choices)
        ):
            break

        print("Invalid selection. Choose each number only once.")

    # Ask whether to exclude confusing characters
    while True:

        exclude = input(
            "\nExclude confusing characters (O, 0, I, l, 1)? (yes/no): "
        ).strip().casefold()

        if exclude in ("yes", "no"):
            break

        print("Please enter yes or no.")

    # Create selected character sets
    character_sets = []

    if "1" in selected_choices:
        character_sets.append(LOWERCASE)

    if "2" in selected_choices:
        character_sets.append(UPPERCASE)

    if "3" in selected_choices:
        character_sets.append(DIGITS)

    if "4" in selected_choices:
        character_sets.append(SYMBOLS)

    # Combine all selected characters
    available_characters = "".join(character_sets)

    if exclude == "yes":

        available_characters = "".join(
            char for char in available_characters
            if char not in CONFUSING_CHARACTERS
        )

        character_sets = [
            "".join(
                char for char in group
                if char not in CONFUSING_CHARACTERS
            )
            for group in character_sets
        ]

        character_sets = [
            group for group in character_sets if group
        ]

    if not available_characters:
        print("No usable characters are available.")
        return

    # Check whether the requested length is sufficient
    if length < len(character_sets):
        print("Password length is too short for all selected types.")
        return

    # Generate at least one character from each selected type
    password_characters = [
        secrets.choice(group)
        for group in character_sets
    ]

    # Fill the remaining password length
    for _ in range(length - len(password_characters)):

        password_characters.append(
            secrets.choice(available_characters)
        )

    # Shuffle the generated characters securely
    secrets.SystemRandom().shuffle(password_characters)

    password = "".join(password_characters)

    # Display generated password
    print("\n================================")
    print("      GENERATED PASSWORD")
    print("================================")

    print(f"\nYour password: {password}")
    print(f"Password length: {len(password)}")

    print("\nPassword generated successfully!")
    print("================================")


# ==========================================================
# SECTION 6: CHECK PASSWORD
# ==========================================================

def check_password():
    """Ask the user for a password and analyse its strength."""

    print("\n================================")
    print("      PASSWORD STRENGTH CHECKER")
    print("================================")

    password = input("\nEnter a sample password to check: ")

    display_password_strength(password)


# ==========================================================
# SECTION 7: MAIN PROGRAM
# ==========================================================

def main():
    """Run the Password Strength Checker and Generator."""

    print("================================")
    print("       PASSWORD SECURITY TOOL")
    print("================================")

    while True:

        print("\nChoose an option:")
        print("1. Check password strength")
        print("2. Generate a secure password")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            check_password()

        elif choice == "2":
            generate_password()

        elif choice == "3":
            print("\nThank you for using Password Security Tool!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# ==========================================================
# SECTION 8: START THE PROGRAM
# ==========================================================

if __name__ == "__main__":
    main()
