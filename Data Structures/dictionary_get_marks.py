student = {"Name": "Aryan", "Marks": 82}


# This function takes a dictionary and a key, and prints the value
def getmarks(student_data, key):
    marks = student_data.get(key)
    print("Marks =", marks)


# Call the function with the dictionary and the key "Marks"
getmarks(student, "Marks") 