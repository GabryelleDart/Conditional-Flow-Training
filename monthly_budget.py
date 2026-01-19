total=0
while True:
    option=input("Enter 'E' to enter an expense, 'V' to view total expenses, or 'Q' to quit: ").upper()
    if option=='E':
        expense_value=float(input("Enter the expense amount:"))
        total+=expense_value
        if total>3000:
            print(f"Warning: Budget exceeded!\nYou exceeded your budget limit in {total-3000}.")
    elif option=='V':
        print(f"Total expenses: {total}")
    elif option=='Q':
        print("Exiting the program.")
        break
    else:
        print("Invalid option. Please try again.")
    