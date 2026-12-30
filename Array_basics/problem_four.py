# Given an array arr of n integers, reverse the order of its elements in place. Reversing an array means that its last element should come first, the second-to-last should come second, and so on.

arr = [1, 2, 3, 4, 5]
n = 5

def rev_array(nums):
    rev_arr =  []
    for num in range(len(nums), 0, -1):
        rev_arr.append(num)
    return rev_arr

print(rev_array(arr))