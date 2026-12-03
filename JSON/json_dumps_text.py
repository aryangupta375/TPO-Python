# json is a ready-made tool for working with JSON data
import json

# A dictionary of food names and their ratings
food_ratings = {"Organic dog food": 2, "human food": 10}

# dumps() changes the dictionary into JSON text (a string)
json_text = json.dumps(food_ratings)

print("Original dictionary:", food_ratings)
print("JSON text:", json_text)