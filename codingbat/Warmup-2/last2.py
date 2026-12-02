def last2(str):
    count = 0
    if len(str) == 0:
        return count
    elif len(str) == 1 or len(str) == 2:
        return count
    elif len(str) > 2:
        substring = str[-2:]
        for i in range(len(str)-2):
            if substring == str[i:i+2]:
                count += 1
        return count


print(last2('hixxhi'))
print(last2('xaxxaxaxx'))
print(last2('axxxaaxx'))

# str = "hixxhi"
# i = 0
# print(str[i:i+2])
# print(str[len(str)-2:len(str)])
