# Given an integer array nums, return the sum of all the elements present in the array nums.

nums = [1,2,3,4,5]

def sum_array(nums):
    total = 0
    
    for num in nums:
        total += num
    return total

print(sum_array(nums))