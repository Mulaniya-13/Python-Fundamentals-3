# Slicing in Python allows you to extract a portion of a string (or other sequence types) by specifying a start index and an end index. The syntax for slicing is `string[start:end]`, where `start` is the index of the first character you want to include, and `end` is the index of the character you want to exclude.
# If we don't provide ending index, it will slice till the end of the string. If we don't provide starting index, it will slice from the beginning of the string.
# And by default, start index is 0 and end index is the length of the string. We can also use negative indexing to slice from the end of the string.
# In slicing the index can be negative, which means it will count from the end of the string. For example, -1 refers to the last character, -2 refers to the second last character, and so on.

word = "Python"

print(word[2:4])

# if it is reversed to negative indexing
print(word[-4:-2])