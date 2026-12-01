def reverse_string(str):
    char = list(str)
    left = 0
    right = len(char) - 1
    while left < right:
        char[left],char[right] = char[right],char[left]
        left += 1
        right -= 1
    return "".join(char)

print(reverse_string("HELLO"))
print(reverse_string("o"))
print(reverse_string("LO"))
print(reverse_string("madam"))
print(reverse_string("12321"))
