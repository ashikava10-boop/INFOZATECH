import csv
import os
from datetime import datetime

FILE_NAME = "bmi_history.csv"

# Function to calculate BMI
def calculate_bmi():

    print("\n----- BMI CALCULATOR -----")

    try:
        weight = float(input("Enter your weight in kg: "))

        unit = input("Enter height unit (cm or m): ").lower().strip()

        if unit == "cm":
            height = float(input("Enter your height in cm: "))
            height = height / 100

        elif unit == "m":
            height = float(input("Enter your height in meters: "))

        else:
            print("Invalid height unit!")
            return

        # Validate input
        if weight <= 0 or height <= 0:
            print("Height and weight must be greater than zero!")
            return

        # Calculate BMI
        bmi = weight / (height ** 2)

        # Classify BMI
        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal"

        elif bmi < 30:
            category = "Overweight"

        else:
            category = "Obese"

        # Display BMI result
        print("\n----- BMI RESULT -----")
        print("Weight:", weight, "kg")
        print("Height:", round(height, 2), "m")
        print("Your BMI:", round(bmi, 2))
        print("Category:", category)

        # Save BMI reading
        file_exists = os.path.exists(FILE_NAME)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Date", "Weight (kg)",
                    "Height (m)", "BMI", "Category"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                weight,
                round(height, 2),
                round(bmi, 2),
                category
            ])

        print("\nBMI reading saved successfully!")

    except ValueError:
        print("Please enter valid numeric values!")

# Function to view BMI history
def view_history():

    print("\n----- BMI HISTORY -----")

    if not os.path.exists(FILE_NAME):
        print("No previous BMI records found.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        print("No previous BMI records found.")
        return

    for i, record in enumerate(records, start=1):
        print("\nReading", i)
        print("Date:", record["Date"])
        print("Weight:", record["Weight (kg)"], "kg")
        print("BMI:", record["BMI"])
        print("Category:", record["Category"])

    # Show BMI changes over time
    if len(records) >= 2:

        previous_bmi = float(records[-2]["BMI"])
        latest_bmi = float(records[-1]["BMI"])

        difference = latest_bmi - previous_bmi

        print("\n----- BMI CHANGE -----")

        if difference > 0:
            print("BMI increased by:", round(difference, 2))

        elif difference < 0:
            print("BMI decreased by:", round(abs(difference), 2))

        else:
            print("BMI remained the same.")

    else:
        print("\nAdd another reading to compare BMI changes.")

# Main program
while True:

    print("\n==============================")
    print("        BMI CALCULATOR")
    print("==============================")

    print("1. Calculate BMI")
    print("2. View BMI History")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        calculate_bmi()

    elif choice == "2":
        view_history()

    elif choice == "3":
        print("\nThank you for using BMI Calculator!")
        break

    else:
        print("Invalid choice! Please try again.")