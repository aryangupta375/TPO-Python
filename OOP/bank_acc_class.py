# A class is a blueprint. Here, the blueprint is for a Bank Account.
class BankAcc:

    # __init__ runs automatically when a new account is created.
    # It stores the account number and balance.
    # The double underscore (__) in front of a name makes it private,
    # which means it is meant to be used only inside this class.
    def __init__(self, acc_no, balance):
        self.__acc_no = acc_no
        self.__balance = balance

    # Method to add money to the balance
    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print("Balance :", self.__balance)


# Values for the account
acc_no = 1000
balance = 2000
amount = 500

# Create an object (a real account) from the blueprint
b1 = BankAcc(acc_no, balance)

# Call the deposit method using a dot and brackets
b1.deposit(amount)