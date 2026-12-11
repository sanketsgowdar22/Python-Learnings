def big_diff(nums):
  largest = max(nums)
  smallest = min(nums)
  
  if len(nums) == 1:
    return 0
  elif len(nums) > 1:
    return largest - smallest
    
