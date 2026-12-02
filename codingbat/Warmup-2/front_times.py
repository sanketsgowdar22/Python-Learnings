def front_times(str, n):
    if n == 0:
        return ""
    elif n > 0 and len(str) >= 3:
        return str[:3] * n
    else:
        return str * n

print(front_times('Chocolate', 2))
print(front_times('Chocolate', 3))
print(front_times('abc', 2))
print(front_times('Chocolate', 0))
print(front_times('C', 2))
print(front_times('Ch', 4))

