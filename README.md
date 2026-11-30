# Python Training Practice

My Python practice programs from the first week of training.

## Folders (study in this order)
1. 01_Basics - print, input, variables, simple formulas
2. 02_Conditional_Statements - if, elif, else
3. 03_Loops - for and while loops
4. 04_Data_Structures - lists and dictionaries
5. 05_Functions - writing and calling functions
6. 06_Exception_Handling - try, except, finally
7. 07_Mini_Projects - Rock Paper Scissors and ATM

# SYNTAX REFERENCE

## 1. Comments
**Definition:** A note for humans. Python ignores it.

    # This is a comment
    print("Hi")   # this is also a comment

## 2. print()
**Definition:** Shows text or values on the screen.

    print("Hello World")
    print("Age is", 18)      # comma joins items with a space

### end=" " inside print
**Definition:** Stops print from going to a new line.

    print(1, end=" ")
    print(2, end=" ")        # output: 1 2

### Empty print()
**Definition:** Prints a blank line.

    print()

### \n (new line)
**Definition:** Moves the text after it to the next line.

    print("Line 1\nLine 2")

## 3. Variables
**Definition:** A name that stores a value.

    name = "Aryan"
    age = 18
    pi = 3.14

## 4. Data Types
**Definition:** The kind of value stored.

    a = 10          # int    (whole number)
    b = 3.5         # float  (decimal number)
    c = "Hello"     # str    (text, always inside quotes)
    d = True        # bool   (True or False)

## 5. input()
**Definition:** Asks the user to type something. It always gives text (str).

    name = input("Enter your name: ")

## 6. Type Conversion: int() and float()
**Definition:** Changes text into a number.

    age = int(input("Enter age: "))         # whole number
    temp = float(input("Enter temp: "))     # decimal number

## 7. Arithmetic Operators
**Definition:** Symbols used for calculations.

    print(10 + 3)    # 13   addition
    print(10 - 3)    # 7    subtraction
    print(10 * 3)    # 30   multiplication
    print(10 / 3)    # 3.33 division (gives decimal)
    print(10 // 3)   # 3    floor division (removes decimal part)
    print(10 % 3)    # 1    remainder after division

## 8. Assignment Operators
**Definition:** Store or update a value in a variable.

    x = 5        # store 5
    x += 2       # same as x = x + 2  (x becomes 7)
    x -= 1       # same as x = x - 1  (x becomes 6)

## 9. Comparison Operators
**Definition:** Compare two values. The result is True or False.

    print(5 == 5)    # True   equal to
    print(5 != 3)    # True   not equal to
    print(5 > 3)     # True   greater than
    print(5 < 3)     # False  less than
    print(5 >= 5)    # True   greater than or equal to
    print(5 <= 3)    # False  less than or equal to

## 10. Logical Operators: and, or
**Definition:** Join two conditions.

    age = 20
    print(age > 18 and age < 60)    # True  (BOTH must be true)
    print(age < 18 or age > 60)     # False (at least ONE must be true)

## 11. Membership Operators: in, not in
**Definition:** Check if something is present (or not present) in a list or text.

    names = ["John", "Alice"]
    print("John" in names)         # True
    print("Bob" not in names)      # True
    print("a" in "apple")          # True

## 12. if / else
**Definition:** Runs code only when a condition is True. Otherwise runs the else part.

    age = 20
    if age >= 18:
        print("Adult")
    else:
        print("Minor")

## 13. if / elif / else
**Definition:** Checks many conditions one by one. Only the first True one runs.

    marks = 75
    if marks >= 90:
        print("A")
    elif marks >= 60:
        print("B")
    else:
        print("C")

## 14. Nested if
**Definition:** An if inside another if.

    age = 20
    has_id = True
    if age >= 18:
        if has_id == True:
            print("Allowed")

## 15. for loop
**Definition:** Repeats code a fixed number of times, or once for each item in a list.

    for name in ["John", "Alice"]:
        print(name)

## 16. range()
**Definition:** Creates a series of numbers to use in a for loop.

    range(5)          # 0, 1, 2, 3, 4
    range(1, 6)       # 1, 2, 3, 4, 5   (stop number is NOT included)
    range(1, 10, 2)   # 1, 3, 5, 7, 9   (step of 2)

    for i in range(1, 4):
        print(i)

## 17. Nested loops
**Definition:** A loop inside another loop. The inner loop runs fully for every round of the outer loop.

    for row in range(1, 4):
        for num in range(row):
            print(num + 1, end=" ")
        print()

## 18. while loop
**Definition:** Repeats code as long as the condition is True.

    count = 1
    while count <= 3:
        print(count)
        count = count + 1

## 19. while True, break and continue
**Definition:**
- `while True` runs forever until you stop it.
- `break` stops the loop completely.
- `continue` skips the rest of this round and goes to the next round.

    while True:
        text = input("Type q to quit: ")
        if text == "q":
            break
        print("You typed:", text)

## 20. Lists
**Definition:** Stores many values in one variable. Index starts from 0.

    students = ["John", "Alice", "Bob"]
    print(students[0])           # John
    students[2] = "Charlie"      # change an item

### List methods and del
    students.append("Ram")       # add at the end
    students.remove("Ram")       # remove by value
    del students[1]              # delete by index

### Empty list
    results = []                 # start empty, then use append()

## 21. Dictionaries
**Definition:** Stores data as key : value pairs.

    student = {"Name": "John", "Marks": 85}
    print(student["Name"])           # access by key
    student["Marks"] = 100           # change a value
    student["School"] = "ABC"        # add a new key
    print(student.get("Name"))       # like [], but gives None if key is missing
    print(student.keys())            # all keys
    print(student.values())          # all values

    for key in student.keys():
        print(key)

## 22. Functions: def and return
**Definition:** A reusable block of code. `def` creates it, `return` sends back an answer.

    def add(x, y):          # x and y are parameters
        return x + y

    answer = add(5, 3)      # calling the function
    print(answer)           # 8

### Function without return
    def greet(name):
        print("Hello", name)

    greet("Aryan")

## 23. try / except / finally
**Definition:** Handles errors so the program does not crash.
- `try` : code that might cause an error
- `except` : runs if that error happens
- `finally` : always runs

    try:
        num = int(input("Enter a number: "))
        print(100 / num)
    except ValueError:
        print("Please type a number")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    finally:
        print("Done")

## 24. import random
**Definition:** Brings in extra tools. The random tools let the computer pick by chance.

    import random

    print(random.randint(1, 100))                 # random whole number 1 to 100
    print(random.choice(["rock", "paper"]))       # random item from a list

## 25. String methods: lower() and upper()
**Definition:** Change text to small or capital letters.

    print("HeLLo".lower())    # hello
    print("HeLLo".upper())    # HELLO

    answer = input("Type something: ").lower()