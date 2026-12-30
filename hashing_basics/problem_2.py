# Given an array of integers, find the element with the second highest frequency. If two elements share the same highest frequency, the one with the smaller value is treated as the highest, apply the same rule for the second highest. If no valid second highest frequency exists, return -1.

arr = [1, 1, 2, 2, 2, 3, 3, 4]

def sec_highest(arr):
    if not arr:
        return -1
    
    seen = {}
    
    for num in arr:
        seen[num] = seen.get(num, 0) +1
    
    counts = sorted(set(seen.values()), reverse=True)
    if len(counts)<2:
        return -1
    
    targ_freq = counts[1]
    
    ans = None
    for num, freq in seen.items():
        if freq == targ_freq:
            if ans is None or num < ans:
                ans = num
    return ans if ans is not None else -1

print(sec_highest(arr))
        
            
        