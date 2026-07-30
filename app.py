import csv
import os

FILE_NAME = "expenses.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    amount = input("Enter Amount: ")
    description = input("Enter Description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\nExpense Added Successfully!\n")


def view_expenses():
    print("\n========== ALL EXPENSES ==========\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        data = list(reader)

    if len(data) == 1:
        print("No Expenses Found.\n")
        return

    print("{:<5} {:<12} {:<15} {:<10} {}".format("No", "Date", "Category", "Amount", "Description"))
    print("-" * 60)

    for i, row in enumerate(data[1:], start=1):
        print("{:<5} {:<12} {:<15} {:<10} {}".format(i, row[0], row[1], row[2], row[3]))

    print()


def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[2])

    print(f"\nTotal Expense = ₹{total:.2f}\n")


def delete_expense():
    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

    if len(reader) == 1:
        print("\nNo Expenses to Delete.\n")
        return

    print("\nExpenses:\n")

    for i, row in enumerate(reader[1:], start=1):
        print(f"{i}. {row[0]} | {row[1]} | ₹{row[2]} | {row[3]}")

    try:
        choice = int(input("\nEnter Expense Number to Delete: "))

        if 1 <= choice < len(reader):
            reader.pop(choice)

            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(reader)

            print("Expense Deleted Successfully.\n")

        else:
            print("Invalid Choice.\n")

    except:
        print("Invalid Input.\n")


def main():

    while True:

        print("====================================")
        print("      EXPENSE TRACKER SYSTEM")
        print("====================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            print("\nThank You!\n")
            break

        else:
            print("\nInvalid Choice.\n")


if __name__ == "__main__":
    main()