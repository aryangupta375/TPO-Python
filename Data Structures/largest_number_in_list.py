numbers = [10, 45, 23, 78, 99, 34]

# Assume the first number is the largest
largest = numbers[0]

# Compare every number with the current largest
for num in numbers:
    if num > largest:
        largest = num

print("The largest number in the list is:", largest)