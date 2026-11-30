print("1. Withdrawal")
print("2. Deposit")
print("3. Check Balance")

choice = int(input("Enter your choice (1-3): "))

balance = 8000

if choice == 1:
    withdraw_amt = int(input("Enter the amount you want to withdraw: "))
    if withdraw_amt > balance:
        print("Insufficient funds. Your current balance is:", balance)
    else:
        # Subtract the withdrawn amount from the balance
        balance = balance - withdraw_amt
        print("Withdrawal successful. Your new balance is:", balance)
elif choice == 2:
    deposit_amt = int(input("Enter the amount you want to deposit: "))
    # Add the deposited amount to the balance
    balance = balance + deposit_amt
    print("Deposit successful. Your new balance is:", balance)
elif choice == 3:
    print("Your current balance is:", balance)
else:
    print("Invalid choice!")