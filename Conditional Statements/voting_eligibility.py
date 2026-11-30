age = int(input("Enter your age: "))
criteria_age = 18  # minimum voting age

# >= means "greater than or equal to"
if age >= criteria_age:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")