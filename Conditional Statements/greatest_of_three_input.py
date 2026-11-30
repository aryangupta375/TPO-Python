a = int(input("Enter First number: "))
b = int(input("Enter Second number: "))
c = int(input("Enter Third number: "))

# Check if a is greater than or equal to both b and c
if a >= b and a >= c:
    print("a is the greatest")
elif b >= a and b >= c:
    print("b is the greatest")
else:
    print("c is the greatest")