# Outer loop controls the rows (1 to 5)
for row in range(1, 6):
    # Inner loop prints the numbers in that row
    for num in range(row):
        # end=" " keeps the next number on the same line
        print(num + 1, end=" ")
    # Empty print() moves to the next line
    print()