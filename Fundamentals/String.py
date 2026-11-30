
"""Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string."""

# a = 'Thirty'
# b = 'Days'
# c = 'of'
# d = 'Python'
# space = ' '

# sentence = a + space + b + space + c + space + d
# print(sentence)


"""Declare a variable named company and assign it to an initial value "Coding For All"."""

Company = 'Coding For All'
# string_len = len(Company)
# print(string_len)


"""Change all the characters to uppercase letters using upper() method."""
# up_letter = Company.upper()
# print(up_letter)


"""Change all the characters to lowercase letters using lower() method."""
# low_letter = Company.lower()
# print(low_letter)


"""Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All."""
# cap = Company.capitalize()   # Make 1st letter of 1st word as uppercase and rest as lower case 
# str_title = Company.title()  # Make 1st letter of each word as uppercase
# swap_str = Company.swapcase()  # Convert upper to lower case and vise versa
# print(cap)
# print(str_title)
# print(swap_str)


"""Cut(slice) out the first word of Coding For All string."""
# str_slice = Company[7:]
# print(str_slice)


"""Check if Coding For All string contains a word Coding using the method index, find or other methods."""
# word = 'Coding'

"""Gives index number if that word is present"""
# print(Company.index(word))  # Raise ValueError
# print(Company.find('Coding'))  # returns -1 if word is not present 
# print(Company.rfind('Coding')) # returns -1 if word is not present

"""Check whether the word is present or not"""

# if Company.find('Coding') != -1:
#     print("Word Coding is present")
# else:
#     print("Word Coding is not present")

# # OR
# print(word in Company)


"""Replace the word coding in the string 'Coding For All' to Python."""

# print(Company.replace('Coding', 'Pyhton'))


"""Change "Python for Everyone" to "Python for All" using the replace method or other methods."""

word = 'Python for Everyone'
print(word.replace('Everyone', 'All'))