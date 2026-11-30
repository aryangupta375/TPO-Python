# Takes the balance, asks for an amount, returns the updated balance
def withdraw(balance):
    amt = int(input("Enter the amount you want to withdraw: "))
    if amt > balance:
        print("Insufficient funds. Your current balance is:", balance)
    else:
        balance = balance - amt
        print("Withdrawal successful. Your new balance is:", balance)
    return balance


def deposit(balance):
    amt = int(input("Enter the amount you want to deposit: "))
    balance = balance + amt
    print("Deposit successful. Your new balance is:", balance)
    return balance


# This one only shows the balance, so nothing is returned
def check_balance(balance):
    print("Your current balance is:", balance)


balance = 8000

print("1. Withdrawal")
print("2. Deposit")
print("3. Check Balance")
print("4. Exit")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    balance = withdraw(balance)
elif choice == 2:
    balance = deposit(balance)
elif choice == 3:
    check_balance(balance)
elif choice == 4:
    print("Exiting the program.")
else:
    print("Invalid choice!")   