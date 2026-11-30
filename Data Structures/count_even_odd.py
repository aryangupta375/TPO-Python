numbers = [10, 45, 22, 78, 99, 34]

even_count = 0
odd_count = 0

for num in numbers:
    # If remainder after dividing by 2 is 0, the number is even
    if num % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1

print("Count of even numbers:", even_count)
print("Count of odd numbers:", odd_count)