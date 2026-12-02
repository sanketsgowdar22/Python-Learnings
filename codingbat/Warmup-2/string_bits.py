# Given a string, return a new string made of every other char starting with the first, 
# so "Hello" yields "Hlo".

def string_bits(str):
  if len(str) == 1:
    return str
  elif len(str) > 1:
    return str[::2]
  elif len(str) == 0:
    return ""
    
print(string_bits('Hello'))
print(string_bits('Hi'))
print(string_bits('Heeololeo'))

