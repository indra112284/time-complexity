s = input("Enter the string: ")

start = 0
max_length = 0
char_index = {}

for end in range(len(s)):
    if s[end] in char_index and char_index[s[end]] >= start:
        start = char_index[s[end]] + 1

    char_index[s[end]] = end

    length = end - start + 1
    if length > max_length:
        max_length = length

print("Length of longest substring:", max_length)