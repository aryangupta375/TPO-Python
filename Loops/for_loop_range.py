# range(5) gives 0, 1, 2, 3, 4
print("range(5):")
for x in range(5):
    print(x)

# range(10, 22) starts at 10 and stops BEFORE 22
print("range(10, 22):")
for x in range(10, 22):
    print(x)

# range(11, 21, 2) jumps 2 each time, so these are odd numbers
print("Odd numbers:")
for x in range(11, 21, 2):
    print(x)

# Starting from an even number gives even numbers
print("Even numbers:")
for x in range(10, 21, 2):
    print(x)