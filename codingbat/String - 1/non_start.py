def non_start(a, b):
  if (len(a) > 1 or len(b) > 2) or (len(a) == 1 or len(b) == 2):
    return a[1::]+ b[1::]

