num_list = [34, 35, 12, 67, 23, 90, 90, 29]

# Empty list for numbers we have already seen
unique_numbers = []

for num in num_list:
    # Add the number only if it is not already in the new list
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original list:", num_list)
print("Unique numbers in the list are:", unique_numbers)