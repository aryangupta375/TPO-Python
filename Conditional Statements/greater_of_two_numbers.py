a = float(input("First number: "))
b = float(input("Second number: "))

# Check all three possibilities one by one
if a > b:
    print(a, "is greater")
elif b > a:
    print(b, "is greater")
else:
    print("Both are equal")