import json

# A dictionary can hold text, True/False, numbers, lists, None
# and even other dictionaries inside it
person = {
    "Name": "Anushka",
    "isTall": False,
    "Hobbies": ["Eating", "Sleeping", "Travelling"],
    "Age": 18,
    "address": {
        "Work": None,
        "Home": ["India", "Delhi"]
    },
    "Friends": [
        {
            "Name": "Neha",
            "Hobbies": ["Eating", "Sleeping"]
        },
        {
            "Name": "Khushi",
            "Hobbies": ["Running", "Trekking"]
        }
    ]
}

# open() opens a file. "w" means write.
# If the file does not exist, Python creates it.
# If it already exists, its old content is replaced.
write_file = open("hello_person.json", "w", encoding="utf-8")

# dump() writes the dictionary into the file as JSON
json.dump(person, write_file)

# close() saves and closes the file. Always do this.
write_file.close()

print("File hello_person.json created")