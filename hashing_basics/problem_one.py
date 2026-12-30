# Given an array of integers, return the value that occurs the maximum number of times.

# If multiple values occur for the same number of times, return the smallest among them.

# If the array is empty return -1.


nums = [4, 8, 4, 2, 8]

def max_small_num(nums):
    if not nums:
        return -1
    
    seen = {}
    
    for num in nums:
        seen[num] = seen.get(num, 0) +1
    
    max_count = 0
    ans = float('inf')
    
    for num, count in seen.items():
        if count > max_count:
            max_count = count
            ans = num
        
        elif count == max_count and num < ans:
            ans = num
    return ans
    
        
print(max_small_num(nums))