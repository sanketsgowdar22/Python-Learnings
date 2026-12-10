def make_bricks(small, big, goal):
  if big * 5 + small < goal:
    return False
  elif goal % 5 <= small:
    return True
  else:
    return False
