text = input("Enter a word or sentence: ")

vowels = "aeiou"
count = 0
vowels_list = []

# lower() makes everything small letters so "A" matches "a"
for char in text.lower():
    if char in vowels:
        # Add the vowel only if we haven't added it before
        if char not in vowels_list:
            vowels_list.append(char)
            count = count + 1

print("Number of unique vowels:", count)
print("Unique vowels in the string:", vowels_list)