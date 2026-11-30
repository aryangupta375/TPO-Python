num_list = [34, 35, 12, 67, 23, 90, 90, 29]

# Empty list to store the results
divisible_by_5 = []

for i in num_list:
    # Remainder 0 means divisible by 5
    if i % 5 == 0:
        divisible_by_5.append(i)

print("Numbers divisible by 5 are:", divisible_by_5)