# The frequency of a number is how many times it appears in an array. 
# Given an array of integers nums, find the highest frequency and the lowest frequency among the numbers that appear in it.
# Return the sum of those two frequencies.

nums = [3,8, 2, 2, 3, 3, 3]

def freq_sum(nums):
    if not nums:
        return -1
    
    seen = {}
    
    for num in nums:
        seen[num] = seen.get(num, 0) +1
    
    counts = sorted(set(seen.values()))

    # high_freq_index = len(counts) - 1
    # high_freq = counts[high_freq_index]
    
    # lowfreq = counts[0]
    
    return max(seen.values() )+ min(seen.values())

print(freq_sum(nums))