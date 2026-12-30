# Given an integer array nums, return the number of odd elements present in the array.


nums = [1,3,5,6,8,12]

def odd_counts(nums):
    count = 0
    
    for num in nums:
        if num % 2 != 0:
            count+=1
    return count

print(odd_counts(nums))