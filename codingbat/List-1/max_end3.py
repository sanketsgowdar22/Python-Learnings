def max_end3(nums):
  if len(nums) == 3:
    if nums[0] > nums[-1] or nums[0] == nums[-1]:
      first = nums[0]
      nums[0] = first
      nums[1] = first
      nums[2] = first
    elif nums[0] < nums[-1]:
      last = nums[-1]
      nums[0] = last
      nums[1] = last
      nums[2] = last
    
  return nums
