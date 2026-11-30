# A simple function that takes text and returns it in capital letters
def change_case(text):
    return text.upper()


# Ordinary functions that return messages
def my_function():
    return "Hello world"


def other_function():
    return "bye bye"


# Pass each message into change_case() to make it uppercase
print(change_case(my_function()))
print(change_case(other_function()))