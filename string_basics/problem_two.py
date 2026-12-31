# Given a string s, check whether it is a valid palindrome.

# A valid palindrome reads the same forward and backward after converting all uppercase letters to lowercase and removing all non-alphanumeric characters.

# Alphanumeric characters include letters and digits.

# Return true if the string is a valid palindrome, otherwise return false.

s = "A man, a plan, a cadnal: Panama"

def is_palindrome(s):
    left, right = 0, len(s) -1
    
    while left <right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
            
print(is_palindrome(s))