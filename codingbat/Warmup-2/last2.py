def last2(str):
    if len(str) == 0:
        return ""
    elif len(str) == 1 or len(str) == 2:
        return str
    elif len(str) > 2:
        substring = str[-2:]
        count = 0
        for i in range(len(str)):
            if substring in str:
                count += 1
        return count


print(last2('hixxhi'))
print(last2('xaxxaxaxx'))
print(last2('axxxaaxx'))
