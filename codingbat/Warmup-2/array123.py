# Given an array of ints, return True if the sequence of numbers 1, 2, 3 appears in the array somewhere.

# array123([1, 1, 2, 3, 1]) → True
# array123([1, 1, 2, 4, 1]) → False
# array123([1, 1, 2, 1, 2, 3]) → True

def array123(nums):
    # sub_arr = [1,2,3] # When you use sub array of the main array
    # n = len(sub_arr)
    for i in range(len(nums) -1):
        if nums[i:i+n] == sub_arr:
            return True
    else:
        return False
    
    print("*"*20)
    
    for i in range(len(nums)-1):
        if nums[i] == 1 and nums[i+1] == 2 and nums[i+2] == 3:
            return True
    else:
        return False

print(array123([1, 1, 2, 3, 1]))
print(array123([1, 1, 2, 4, 1]))
print(array123([1, 1, 2, 1, 2, 3]))
