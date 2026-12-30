# Given an integer array nums, return true if it is sorted in non-decreasing order. Otherwise, return false.



nums = [1, 2, 2, 7, 5]


def is_sorted(nums):
    if len(nums) <= 0:
        return True
    
    for curr, nxt in zip(nums, nums[1:]):
        if curr > nxt:
            return False
    return True
    
print(is_sorted(nums))    
    