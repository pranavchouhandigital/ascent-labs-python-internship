
# ==========================================================
# PROJECT: TIP & SPLIT CALCULATOR
# LANGUAGE: PYTHON
# ==========================================================


# ==========================================================
# SECTION 1: GET BILL AMOUNT
# ==========================================================

def get_bill():
    """Get a valid bill amount from the user."""

    while True:
        try:
            bill = float(input("\nEnter the total bill amount: ₹"))

            if bill > 0:
                return round(bill, 2)
            else:
                print("Bill amount must be greater than zero.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# ==========================================================
# SECTION 2: GET TIP PERCENTAGE
# ==========================================================

def get_tip():
    """Allow the user to select a preset or custom tip."""

    print("\nChoose your tip percentage:")
    print("1. 5%")
    print("2. 10%")
    print("3. 15%")
    print("4. Custom")

    while True:
        choice = input("Enter your choice (1-4): ").strip()

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice! Choose between 1 and 4.")

    if choice == "1":
        return 5

    elif choice == "2":
        return 10

    elif choice == "3":
        return 15

    else:
        while True:
            try:
                tip = float(input("Enter custom tip percentage: "))

                if tip >= 0:
                    return tip
                else:
                    print("Tip cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")


# ==========================================================
# SECTION 3: GET NUMBER OF PEOPLE
# ==========================================================

def get_people():
    """Get the number of people sharing the bill."""

    while True:
        try:
            people = int(
                input("\nHow many people are splitting the bill? ")
            )

            if people > 0:
                return people
            else:
                print("Please enter at least one person.")

        except ValueError:
            print("Please enter a valid whole number.")


# ==========================================================
# SECTION 4: GET PARTICIPANT NAME
# ==========================================================

def get_name():
    """Get a valid participant name."""

    while True:
        name = input("Enter participant name: ").strip()

        if name:
            return name
        else:
            print("Name cannot be empty.")


# ==========================================================
# SECTION 5: CALCULATE TIP
# ==========================================================

def calculate_tip(bill, tip_percent):
    """Calculate the tip amount."""

    return round(bill * tip_percent / 100, 2)


# ==========================================================
# SECTION 6: CALCULATE EQUAL SHARE
# ==========================================================

def calculate_share(total_bill, people):
    """Calculate each person's equal share."""

    return total_bill / people


# ==========================================================
# SECTION 7: EQUAL SPLITTING
# ==========================================================

def equal_split(total_bill, people):
    """Collect participant names and divide the bill equally."""

    participants = []

    share = calculate_share(total_bill, people)

    for i in range(people):

        print(f"\nParticipant {i + 1}")

        name = get_name()

        participants.append({
            "name": name,
            "amount": share
        })

    return participants


# ==========================================================
# SECTION 8: UNEQUAL SPLITTING BY FIXED AMOUNT
# ==========================================================

def unequal_split(total_bill, people):
    """Collect names and individual fixed contributions."""

    while True:

        participants = []

        print("\nEnter participant names and contributions:")

        for i in range(people):

            print(f"\nParticipant {i + 1}")

            name = get_name()

            while True:
                try:
                    amount = float(
                        input(f"Enter {name}'s contribution: ₹")
                    )

                    if amount >= 0:
                        participants.append({
                            "name": name,
                            "amount": round(amount, 2)
                        })
                        break
                    else:
                        print("Amount cannot be negative.")

                except ValueError:
                    print("Please enter a valid number.")

        contributed_total = round(
            sum(person["amount"] for person in participants), 2
        )

        if contributed_total == total_bill:

            print("\nContributions match the total bill!")
            return participants

        else:

            difference = round(total_bill - contributed_total, 2)

            print("\nContributions do not match the total bill.")

            if difference > 0:
                print(f"Remaining amount: ₹{difference:.2f}")
            else:
                print(f"Extra amount: ₹{abs(difference):.2f}")

            print("Please enter the details again.")


# ==========================================================
# SECTION 9: UNEQUAL SPLITTING BY PERCENTAGE
# ==========================================================

def percentage_split(total_bill, people):
    """Collect names and percentages for each participant."""

    while True:

        participants = []

        print("\nEnter participant names and percentages:")

        for i in range(people):

            print(f"\nParticipant {i + 1}")

            name = get_name()

            while True:
                try:
                    percent = float(
                        input(f"Enter {name}'s percentage: ")
                    )

                    if 0 <= percent <= 100:
                        break
                    else:
                        print("Percentage must be between 0 and 100.")

                except ValueError:
                    print("Please enter a valid number.")

            participants.append({
                "name": name,
                "percentage": percent
            })

        total_percentage = sum(
            person["percentage"] for person in participants
        )

        if round(total_percentage, 2) == 100:
            break

        else:
            print("\nPercentages must add up to 100%.")
            print(f"Your total: {total_percentage:.2f}%")
            print("Please enter the details again.")

    # Calculate each participant's contribution

    for person in participants:

        amount = round(
            total_bill * person["percentage"] / 100, 2
        )

        person["amount"] = amount

    return participants


# ==========================================================
# SECTION 10: DISPLAY BILL PREVIEW
# ==========================================================

def show_bill_preview(bill, tip_percent, tip_amount, total_bill):
    """Display the final bill before splitting."""

    print("\n================================")
    print("         BILL CALCULATION")
    print("================================")

    print(f"Original bill: ₹{bill:.2f}")
    print(f"Tip percentage: {tip_percent}%")
    print(f"Tip amount: ₹{tip_amount:.2f}")

    print("--------------------------------")
    print(f"FINAL AMOUNT: ₹{total_bill:.2f}")
    print("================================")


# ==========================================================
# SECTION 11: DISPLAY FINAL SUMMARY
# ==========================================================

def show_summary(
    bill, tip_amount, total_bill, participants, method
):
    """Display the final bill and participant breakdown."""

    print("\n================================")
    print("          BILL SUMMARY")
    print("================================")

    print(f"Original bill: ₹{bill:.2f}")
    print(f"Tip amount: ₹{tip_amount:.2f}")
    print(f"Total bill: ₹{total_bill:.2f}")

    print("\nIndividual contributions:")

    for person in participants:

        if method == "percentage":
            print(
                f"{person['name']}: "
                f"{person['percentage']:.2f}% = "
                f"₹{person['amount']:.2f}"
            )

        else:
            print(
                f"{person['name']}: "
                f"₹{person['amount']:.2f}"
            )

    total_contributed = sum(
        person["amount"] for person in participants
    )

    print("--------------------------------")
    print(f"Total contributed: ₹{total_contributed:.2f}")
    print("================================")
    print("Thank you for using Tip & Split Calculator!")


# ==========================================================
# SECTION 12: MAIN FUNCTION
# ==========================================================

def main():
    """Run the complete Tip & Split Calculator."""

    print("================================")
    print("      TIP & SPLIT CALCULATOR")
    print("================================")

    # Choose splitting method

    print("\nChoose splitting method:")
    print("1. Equal splitting")
    print("2. Unequal splitting (Fixed Amount)")
    print("3. Unequal splitting (Percentage)")

    while True:

        choice = input("Enter your choice (1, 2 or 3): ").strip()

        if choice in ["1", "2", "3"]:
            break
        else:
            print("Invalid choice! Enter 1, 2 or 3.")

    # Get bill and tip details

    bill = get_bill()
    tip_percent = get_tip()

    # Calculate tip and final bill

    tip_amount = calculate_tip(bill, tip_percent)
    total_bill = round(bill + tip_amount, 2)

    # Display final bill before splitting

    show_bill_preview(
        bill,
        tip_percent,
        tip_amount,
        total_bill
    )

    # Get number of people

    people = get_people()

    # METHOD 1: EQUAL SPLITTING

    if choice == "1":

        participants = equal_split(total_bill, people)

        show_summary(
            bill,
            tip_amount,
            total_bill,
            participants,
            "equal"
        )

    # METHOD 2: FIXED AMOUNT SPLITTING

    elif choice == "2":

        participants = unequal_split(total_bill, people)

        show_summary(
            bill,
            tip_amount,
            total_bill,
            participants,
            "fixed"
        )

    # METHOD 3: PERCENTAGE SPLITTING

    elif choice == "3":

        participants = percentage_split(total_bill, people)

        show_summary(
            bill,
            tip_amount,
            total_bill,
            participants,
            "percentage"
        )


# ==========================================================
# SECTION 13: START THE PROGRAM
# ==========================================================

if __name__ == "__main__":
    main()
