def rotate_left3(nums):
  if len(nums) == 3:
    first = nums[0]
    second = nums[1]
    third = nums[2]
    nums[0] = second
    nums[1] = third
    nums[2] = first
    
  return nums
    