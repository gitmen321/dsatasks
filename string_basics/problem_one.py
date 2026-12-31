# A string is given as an array of characters s.
# Reverse their order in the same array so that the last character comes first,
# the second-to-last character comes second, and so on. The reversal should use only a constant amount of extra memory.

s = ["h", "e", "l", "l", "o"]

def reverstrng(s):
    
    left, right = 0, len(s) - 1
    
    while left <= right:
        s[left], s[right] = s[right], s[left]
        left +=1
        right -=1
    return s

print(reverstrng(s))