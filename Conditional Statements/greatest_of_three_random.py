# random lets the computer pick numbers by chance
import random

# Pick a random whole number from 1 to 100, three times
a = random.randint(1, 100)
b = random.randint(1, 100)
c = random.randint(1, 100)

print("Random numbers are:", a, b, c)

# 'and' means BOTH conditions must be true
# >= is used so that equal numbers are also handled
if a >= b and a >= c:
    print("a is the greatest")
elif b >= a and b >= c:
    print("b is the greatest")
else:
    print("c is the greatest")