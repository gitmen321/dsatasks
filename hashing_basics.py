arr = [2,4,3,2, 4, 5,2, 5, 6]

def findCount(arr, n):
    count = 0

    for num in arr:
        if num == n:
            count+=1
    return count

result = findCount(arr, 2)

# print(result)


def findCount2(arr):
    freq = {}
    highEle = None
    max_freq = 0
    lowele = None

    for num in arr:
        freq[num] = freq.get(num, 0) +1
        if freq[num] > max_freq:
            max_freq = freq[num]
            highEle = num
    return highEle

    
    


result2 = findCount2(arr)

print(result2)
