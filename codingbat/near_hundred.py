def near_hundred(n):
    if 90 <= n <= 110 or 190 <= n <= 210:
      return True
    else:
      return False
  
print(near_hundred(93)) 
print(near_hundred(90)) 
print(near_hundred(89)) 
