# Expense Tracker

expensesList = []

print("Welcome to the Expense Tracker!")

while True:
    print("\n===== MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # Add Expense
    if choice == 1:
        date = input("Enter Date: ")
        category = input("Enter Category: ")
        detail = input("Enter Detail: ")
        amount = float(input("Enter Expense Amount: "))

        expense = {
            "date": date,
            "category": category,
            "detail": detail,
            "amount": amount
        }

        expensesList.append(expense)
        print("\nExpense Added Successfully!")

    # View All Expenses
    elif choice == 2:
        if len(expensesList) == 0:
            print("No expenses recorded yet.")
        else:
            print("\n===== All Expenses =====")
            count = 1
            for eachkharcha in expensesList:
                print(f"{count}. Date: {eachkharcha['date']}")
                print(f"   Category: {eachkharcha['category']}")
                print(f"   Detail: {eachkharcha['detail']}")
                print(f"   Amount: ₹{eachkharcha['amount']}")
                print()
                count += 1

    # Total Expenses
    elif choice == 3:
        total = 0

        for eachkharcha in expensesList:
            total = total + eachkharcha["amount"]

        print(f"\nTotal Expenses = ₹{total}")

    # Exit
    elif choice == 4:
        print("Exiting the Expense Tracker. Goodbye!")
        break

    # Invalid Choice
    else:
        print("Invalid Choice. Try Again.")
