Expense = []

def add_expense(amount, category):
    Expense.append({"amount": amount, "category": category})

def total_expenses():
    return sum(expense['amount'] for expense in Expense)

def show_statistics():
    total = total_expenses()
    print(f"Total Expenses: {total}")
    print(f"Average Expenses: {total / len(Expense) if Expense else 0}")
    print(f"Maximal Expenses: {max(expense['amount'] for expense in Expense) if Expense else 0}")
    print(f"Minimal Expenses: {min(expense['amount'] for expense in Expense) if Expense else 0}")
    print(f"Last Expense: {Expense[-1]['amount'] if Expense else 'No expenses added'}")

def category_list(category):
    return [expense for expense in Expense if expense['category'] == category]


def find_expenses():
    print("1. See the full list of expenses")
    print("2. See the full list of expenses for a specific category")
    print("3. See the total amount of expenses for a specific category")
    
    choice = input("Enter your choice: ")
    while choice not in ["1", "2", "3"]:
        print("Invalid choice. Please try again.")
        choice = input("Enter your choice: ")
    

    if choice == "1":
        for expense in Expense:
            print(f"Amount: {expense['amount']}, Category: {expense['category']}")

    elif choice == "2":
        category = input("Enter the category: ")
        expenses = category_list(category)
        for expense in expenses:
            print(f"Amount: {expense['amount']}, Category: {expense['category']}")

    elif choice == "3":
        category = input("Enter the category: ")
        total = sum(expense['amount'] for expense in category_list(category))
        print(f"Total Expenses for {category}: {total}")
