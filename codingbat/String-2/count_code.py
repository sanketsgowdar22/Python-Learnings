def count_code(str):
  count = 0

  for i in range(len(str) - 3):
    if str[i:i+2] == "co" and str[i+3] == "e":
      if 'a' <= str[i+2] <= 'z':
        count += 1

  return count
