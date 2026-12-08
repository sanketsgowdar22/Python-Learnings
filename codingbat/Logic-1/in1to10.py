def in1to10(n, outside_mode):
  if (1 <= n <= 10) and outside_mode == False:
    return True
  elif (n <= 1 or n >= 10) and outside_mode == True:
    return True
  else:
    return False
