'''String Methods'''

'''1. Len() Method: The len() method returns the number of characters in a string. It counts all characters, including spaces and special characters.'''
text = "Taruni!"
length = len(text)
print(length)

'''2. Count() Method: The count() method returns the number of occurrences of a substring in a string.
        It takes the substring as an argument and counts how many times it appears in the string.'''
text = "Taruni is a student. Taruni is a good student."
substring = "Taruni"
count = text.count(substring)
print(count)

'''3. Find() Method: The find() method returns the index of the first occurrence of a substring in a string.
        It takes the substring as an argument and returns the index of its first occurrence. If the substring is not found, it returns -1.'''
text = "Taruni is a student. Taruni is a good student."
substring = "Taruni"
index = text.find(substring)
print(index)

'''4. Escape sequences: Escape sequences are special characters that are used to represent certain characters in a string.'''
text = "Taruni said, \"Hello, World!\""
print(text)

'''5. Replace() Method: The replace() method is used to replace a specified substring with another substring in a string.'''
text = "Taruni is a student. Taruni is a good student."
new_text = text.replace("Taruni", "John")
print(new_text)

'''6. UPPER() Method: The upper() method is used to convert all characters in a string to uppercase.'''
text = "Taruni is a student."
upper_text = text.upper()
print(upper_text)

'''7. Lower() Method: The lower() method is used to convert all characters in a string to lowercase.'''
text = "TARUNI IS A STUDENT."
lower_text = text.lower()
print(lower_text)

'''8. Title() Method: The title() method is used to convert the first character of each word in a string to uppercase and the rest of the characters to lowercase.'''
text = "taruni is a student."
title_text = text.title()
print(title_text)

'''9. Capitalize() Method: The capitalize() method is used to convert the first character of a string to uppercase and the rest of the characters to lowercase.'''
text = "taruni is a student."
capitalize_text = text.capitalize()
print(capitalize_text)

'''10. isupper() Method: The isupper() method is used to check if all characters in a string are uppercase. It returns True if all characters are uppercase, and False otherwise.'''
text = "TARUNI IS A STUDENT."
is_upper = text.isupper()
print(is_upper)

'''11. islower() Method: The islower() method is used to check if all characters in a string are lowercase. It returns True if all characters are lowercase, and False otherwise.'''
text = "taruni is a student."
is_lower = text.islower()
print(is_lower)

'''12. isalpha() Method: The isalpha() method is used to check if all characters in a string are alphabetic (letters). It returns True if all characters are alphabetic, and False otherwise.'''
text = "taruni is a student."
is_alpha = text.isalpha()
print(is_alpha)

'''13. isdigit() Method: The isdigit() method is used to check if all characters in a string are digits (numbers). It returns True if all characters are digits, and False otherwise.'''
text = "12345"
is_digit = text.isdigit()
print(is_digit)

'''14. isalnum() Method: The isalnum() method is used to check if all characters in a string are alphanumeric (letters and numbers). It returns True if all characters are alphanumeric, and False otherwise.'''
text = "taruni123"
is_alnum = text.isalnum()
print(is_alnum)

'''15. Startswith() Method: The startswith() method is used to check if a string starts with a specified substring. It returns True if the string starts with the substring, and False otherwise.'''
text = "taruni is a student."
starts_with = text.startswith("taruni")
print(starts_with)

'''16. Endswith() Method: The endswith() method is used to check if a string ends with a specified substring. It returns True if the string ends with the substring, and False otherwise.'''
text = "taruni is a student."
ends_with = text.endswith("student.")
print(ends_with)

'''17. Strip() Method: The strip() method is used to remove leading and trailing whitespace characters from a string. It returns a new string with the whitespace removed.'''
text = "   taruni is a student.   "
strip_text = text.strip()
print(strip_text)

'''18. lstrip() Method: The lstrip() method is used to remove leading whitespace characters from a string. It returns a new string with the leading whitespace removed.'''
text = "   taruni is a student.   "
lstrip_text = text.lstrip()
print(lstrip_text)

'''19. rstrip() Method: The rstrip() method is used to remove trailing whitespace characters from a string. It returns a new string with the trailing whitespace removed.'''
text = "   taruni is a student.   "
rstrip_text = text.rstrip()
print(rstrip_text)

'''20. Split() Method: The split() method is used to split a string into a list of substrings based on a specified delimiter. It returns a list of substrings.'''
text = "taruni is a student."
split_text = text.split(" ")
print(split_text)

'''21. Join() Method: The join() method is used to join a list of strings into a single string, using a specified delimiter. It returns a new string that is the concatenation of the list elements, separated by the delimiter.'''
words = ["taruni", "is", "a", "student."]
joined_text = " ".join(words)
print(joined_text)

'''22. concat() Method: The concat() method is used to concatenate two or more strings into a single string. It returns a new string that is the concatenation of the input strings.'''
text1 = "taruni"
text2 = " is a student."
concatenated_text = text1 + text2
print(concatenated_text)

'''23. Format() Method: The format() method is used to format strings by replacing placeholders with specified values. It returns a new string with the placeholders replaced by the provided values.'''
name = "taruni"
age = 20
formatted_text = "My name is {} and I am {} years old.".format(name, age)
print(formatted_text)


''''24. .format() Method: The .format() method is used to format strings by replacing placeholders with specified values. It returns a new string with the placeholders replaced by the provided values.'''
name = "taruni"
age = 20
formatted_text = "My name is {} and I am {} years old.".format(name, age)
print(formatted_text)

'''25. f-strings: f-strings (formatted string literals) are a way to embed expressions inside string literals, using curly braces {}. They provide a concise and readable way to format strings.'''
name = "taruni"
age = 20
formatted_text = f"My name is {name} and I am {age} years old."
print(formatted_text)

'''26. isspace() Method: The isspace() method is used to check if all characters in a string are whitespace characters. It returns True if all characters are whitespace, and False otherwise.'''
text = "   "
is_space = text.isspace()
print(is_space)

'''27. isdecimal() Method: The isdecimal() method is used to check if all characters in a string are decimal characters. It returns True if all characters are decimal, and False otherwise.'''
text = "12345"
is_decimal = text.isdecimal()
print(is_decimal)

'''to place a string in center of a given width, you can use the center() method. The center() method takes two arguments: the width of the string and an optional fill character. It returns a new string that is centered within the specified width, with the fill character used to pad the string on both sides.'''

'''to remove a particular word in a string, you can use the replace() method. The replace() method takes two arguments: the substring to be replaced and the substring to replace it with. It returns a new string with the specified substring replaced by the new substring.'''

