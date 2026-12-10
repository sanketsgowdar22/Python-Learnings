def close_far(a, b, c):
  a_diff = abs(a - b)
  b_diff = abs(a - c)
  c_diff = abs(b - c)
  
  if (a_diff <= 1) and (b_diff >= 2) and (c_diff >= 2):
    return True
  elif ((b_diff <= 1) and (a_diff >= 2) and (c_diff >= 2)):
    return True
  else:
    return False
