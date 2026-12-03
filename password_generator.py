
import string
import secrets
import csv
import os
from datetime import datetime

FILE_NAME = "password_history.csv"

# Function to generate password
def generate_password():

    print("\n===== PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Password length must be positive!")
            return

        letters = input("Include letters? (y/n): ").lower()
        numbers = input("Include numbers? (y/n): ").lower()
        symbols = input("Include symbols? (y/n): ").lower()

        characters = ""

        selected_sets = []

        if letters == "y":
            characters += string.ascii_letters
            selected_sets.append(string.ascii_letters)

        if numbers == "y":
            characters += string.digits
            selected_sets.append(string.digits)

        if symbols == "y":
            characters += string.punctuation
            selected_sets.append(string.punctuation)

        if not selected_sets:
            print("Please select at least one character type!")
            return

        if length < len(selected_sets):
            print("Password length is too short for selected options!")
            return

        # Ensure every selected character type is included
        password_chars = [
            secrets.choice(char_set)
            for char_set in selected_sets
        ]

        # Fill the remaining password length
        for i in range(length - len(password_chars)):
            password_chars.append(secrets.choice(characters))

        # Shuffle the password characters
        secrets.SystemRandom().shuffle(password_chars)

        password = "".join(password_chars)

        print("\n----- GENERATED PASSWORD -----")
        print("Your Password:", password)

        # Save password in CSV file
        file_exists = os.path.exists(FILE_NAME)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Date",
                    "Password",
                    "Length",
                    "Character Types"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                password,
                length,
                ", ".join(
                    name for name, choice in [
                        ("Letters", letters),
                        ("Numbers", numbers),
                        ("Symbols", symbols)
                    ] if choice == "y"
                )
            ])

        print("Password saved successfully!")

    except ValueError:
        print("Please enter a valid number!")

# Main program
def main():

    while True:

        print("\n==============================")
        print("       PASSWORD GENERATOR")
        print("==============================")
        print("1. Generate Password")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_password()

        elif choice == "2":
            print("Thank you for using Password Generator!")
            break

        else:
            print("Invalid choice! Please try again.")

# Run the program
if __name__ == "__main__":
    main()
    