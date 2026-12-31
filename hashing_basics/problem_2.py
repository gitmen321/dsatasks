# Given an array of integers, find the element with the second highest frequency. If two elements share the same highest frequency, the one with the smaller value is treated as the highest, apply the same rule for the second highest. If no valid second highest frequency exists, return -1.

arr = [3, 3, 2, 2, 2, 5, 5, 4]

def sec_highest(arr):
    
    if not arr:
        return -1
    
    seen = {}
    
    for num in arr:
        seen[num] = seen.get(num, 0 ) + 1
    
    counts = sorted(set(seen.values()), reverse=True)
    
    if len(counts <2):
        return -1
    
    targ_count = counts[1]
    
    ans = None
    
    for num, freq in seen.items():
        if freq == targ_count:
            if ans == None or num < ans:
                ans = num
    return None if ans == None else ans
    
    
    
print(sec_highest(arr))
        
            
        