# Given 2 strings, a and b, return the number of the positions where they contain the same length 2 substring. 
# So "xxcaazz" and "xxbaaz" yields 3, since the "xx", "aa", and "az" substrings appear in the same place in both strings.

# string_match('xxcaazz', 'xxbaaz') → 3
# string_match('abc', 'abc') → 2
# string_match('abc', 'axc') → 0

def string_match(a, b):
  count = 0
  str_len = min(len(a) , len(b))
  
  for i in range(str_len - 1):
    sub_str_a = a[i:i+2]
    sub_str_b = b[i:i+2]
    if sub_str_a == sub_str_b:
      count += 1
      
  return count

print(string_match('xxcaazz', 'xxbaaz'))


# ls=[1,3,5,2,6,8,3]
# ls.sort()
# print(ls)

# ls=[1,3,5,2,6,8,3]
# ls2=sorted(ls)
# print(ls2)

# matrix = [[0] * 3]*2
# print(matrix)
