def common_end(a, b):
  if len(a) > 1 or len(b) > 1:
    if a[0] == b[0] or a[len(a) - 1] == b[len(b) -1]:
      return True
    else:
      return False
  else:
    return False
    
