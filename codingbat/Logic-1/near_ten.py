def near_ten(num):
  rem = num % 10
  if 8 <= rem <= 12 or rem < 3:
    return True
  elif 8 <= num <= 12:
    return True
  else:
    return False
