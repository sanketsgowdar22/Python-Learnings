def centered_average(nums):
  largest = max(nums)
  smallest = min(nums)
  
  nums.remove(largest)
  nums.remove(smallest)
  
  count = 0
  sum = 0
  
  for i in nums:
    sum = sum + i
    count += 1
    
  return sum / count
