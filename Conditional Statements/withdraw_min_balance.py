withdraw_amt = int(input("Enter the amount you want to withdraw: "))

balance = 8000
min_balance = 4000

if withdraw_amt > balance:
    # Asking for more money than the account has
    print("Insufficient funds. Your current balance is:", balance)
elif withdraw_amt > (balance - min_balance):
    # Balance would fall below the minimum
    print("Withdrawal amount exceeds limit. Minimum balance required:", min_balance)
else:
    # Withdrawal is allowed
    print("Withdrawal successful. Your new balance is:", balance - withdraw_amt)