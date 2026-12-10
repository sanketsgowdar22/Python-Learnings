def no_teen_sum(a, b, c):
  a = fix_teen(a)
  b = fix_teen(b)
  c = fix_teen(c)
  
  return a + b + c
    
def fix_teen(n):
  if (13 <= n <= 14):
    return 0
  elif (17 <= n <= 19):
    return 0
  else:
    return n
