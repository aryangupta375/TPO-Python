# Outer loop: n goes from 1 to 10
for n in range(1, 11):
    # Start the total from 0 for every n
    total = 0

    # Inner loop: add 1, 2, 3 ... up to n
    for j in range(1, n + 1):
        total = total + j

    print("Sum of first", n, "numbers is:", total)