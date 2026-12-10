def round_sum(a, b, c):
  return round10(a) + round10(b) + round10(c)
  
def round10(num):
  n = num % 10
  if n < 5:
    return num - n
  elif n >= 5:
    return num + (10-n)
