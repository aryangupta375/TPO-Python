numbers = [10, 45, 23, 78, 99, 34]

# Assume the first number is the smallest
smallest = numbers[0]

# Compare every number with the current smallest
for num in numbers:
    if num < smallest:
        smallest = num

print("The smallest number in the list is:", smallest)