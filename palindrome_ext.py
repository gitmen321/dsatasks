
n = 1211

def plindrome_num(n):
    reverse_num = 0
    dup = n

    while dup>0:
        last_digit = dup%10
        dup = dup //10

        reverse_num = (reverse_num*10 ) + last_digit

    return True if reverse_num == n else False


print(plindrome_num(n))