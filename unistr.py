Strings = ["apple", "orange", "banana","rewqiugfds"]

# Find the string with the maximum unique characters
max_string = max(Strings, key=lambda s: len(set(s)))

print(f"The string with the most unique characters is: {max_string}")
