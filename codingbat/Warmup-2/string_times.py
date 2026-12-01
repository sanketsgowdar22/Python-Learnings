def string_times(str, n):
    if n == 0:
        return ""
    elif n > 0:
        return str*n

print(string_times('Hi', 3))
print(string_times('Hi', 2))
print(string_times('Hi', 1))
print(string_times('Hi', 0))
