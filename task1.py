# Question 2: String Methods
word = "I am a dedicated software Engineer"

print(f"Original string: '{word}'")
print()

# upper()
uppercase = word.upper()
print(f"word.upper() = '{uppercase}'")

# lower()
lowercase = word.lower()
print(f"lowercase = '{lowercase}'")

word_list = word.split()
print(f"split = {word_list}")
print(f"word type: {type(word_list)}")
print(f"Length: {len(word_list)} words")

# replace()
replaced = word.replace("Engineer", "Developer")
print(f"word.replace('Engineer', 'Developer') = '{replaced}'")