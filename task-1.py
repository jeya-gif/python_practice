def get_expenses(days):
    expenses = []

    for day in range(1, days + 1):
        amount = float(input(f"Enter expense for Day {day}: "))
        expenses.append(amount)

    return expenses
def analyze_expenses(expenses):
    total = sum(expenses)
    average = total / len(expenses)
    highest = max(expenses)

    print("\n")
    print("Total Expense:", total)
    print("Average Expense:", average)
    print("Highest Expense:", highest)
def expense_tracker():
    days = int(input("Enter number of days: "))
    expenses = get_expenses(days)
    analyze_expenses(expenses)

expense_tracker()