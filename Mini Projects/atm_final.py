# Withdraw: rejects zero/negative amounts and too-large amounts
def withdraw(balance):
    amt = int(input("Enter the amount you want to withdraw: "))
    if amt <= 0:
        print("Invalid amount")
    elif amt > balance:
        print("Insufficient funds. Your current balance is:", balance)
    else:
        balance = balance - amt
        print("Withdrawal successful. Your new balance is:", balance)
    return balance


# Deposit: rejects zero/negative amounts
def deposit(balance):
    amt = int(input("Enter the amount you want to deposit: "))
    if amt <= 0:
        print("Invalid amount")
    else:
        balance = balance + amt
        print("Deposit successful. Your new balance is:", balance)
    return balance


def check_balance(balance):
    print("Your current balance is:", balance)


balance = 8000

# Repeat the menu until the user chooses Exit
while True:
    # \n prints a blank line before the menu
    print("\n1. Withdrawal")
    print("2. Deposit")
    print("3. Check Balance")
    print("4. Exit")

    # try/except stops the program from crashing if the user types text
    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            balance = withdraw(balance)
        elif choice == 2:
            balance = deposit(balance)
        elif choice == 3:
            check_balance(balance)
        elif choice == 4:
            print("Exiting the program.")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid input. Please enter a number.")