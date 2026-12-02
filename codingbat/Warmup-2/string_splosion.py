# Given a non-empty string like "Code" return a string like "CCoCodCode".

def string_splosion(str):
    if len(str) == 0:
        return ""
    elif len(str) == 1:
        return str
    elif len(str) > 1:
        result = str[0]
        for i in range(2,len(str)+1):
            result += str[:i]
        return result
            
print(string_splosion('Code')) # 'CCoCodCode'
print(string_splosion('abc')) # 'aababc'
print(string_splosion('ab')) #'aab'
print(string_splosion('a'))
