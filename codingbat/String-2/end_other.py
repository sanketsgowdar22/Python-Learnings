def end_other(a, b):
  a = a.lower()
  b = b.lower()
  
  if len(a) < len(b):
    if b.endswith(a):
      return True
    else:
      return False
  elif len(b) < len(a):
    if a.endswith(b):
      return True
    else:
      return False
  elif len(a) == len(b):
    if a in b:
      return True
    else:
      return False
    
