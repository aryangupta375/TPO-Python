year = int(input("Enter the year: "))

# % gives the remainder after division
# Leap year rule:
# - divisible by 4 and NOT divisible by 100, OR
# - divisible by 400
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")