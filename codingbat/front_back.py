def front_back(str):
  if len(str) == 0:
    return str
  elif len(str) == 1:
    return str
  else: 
    return str[-1]+str[1:-1]+str[0]

print(front_back("sanket")) 
print(front_back("a")) 
print(front_back(""))                   
