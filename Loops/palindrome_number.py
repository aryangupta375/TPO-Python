num = int(input("Enter a number: "))

# Keep the original number for comparing later
original = num
reversed_num = 0

# Keep going until no digits are left
while num > 0:
    # % 10 gives the last digit (563 -> 3)
    digit = num % 10
    # Add the digit to the reversed number
    reversed_num = reversed_num * 10 + digit
    # // 10 removes the last digit (563 -> 56)
    num = num // 10

print("Number is:", original)
print("Reversed number is:", reversed_num)

if original == reversed_num:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")