from utils import add_expense, find_expenses, show_statistics, Expense

while True:
    print("1. Add Expense")
    print("2. View Statistics")
    print("3. Find Expenses")
    print("4. Exit")
    while True:
        choice = input("Enter your choice: ")
        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please try again.")
        else:
            break


    if choice == "1":
        add_expense(float(input("Enter the amount: ")), input("Enter the category: "))

    elif choice == "2":
        show_statistics()
            
    elif choice == "3":
        find_expenses()
            

    elif choice == "4":
        break
