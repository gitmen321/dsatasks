# Given a string s containing digits from 0 to 9, find the largest odd number that appears as a substring of s. A substring is a continuous part of the string. Its digits must sit next to each other and stay in their original order.

# Return the answer as a string without leading zeros. If no odd number can be formed, the answer is the empty string "".

s = "0214638"

def find_larg_odd(s):
    
    result = ""
    
    for i in range(len(s) -1, -1, -1):
        if int(s[i]) % 2 != 0:
            result = s[:i+1]
            break
    
    start = 0
    
    for i in range(len(result)):
        if result[i] == 0:
            start +=1
        else:
            break
    return result[start:]


print(find_larg_odd(s))