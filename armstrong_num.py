n = 371

def is_amstrong(n):
    dup = n
    sum = 0
    num_digits = len(str(n))

    while dup>0:
        last_digit = dup % 10 

        dup = dup // 10

        sum = sum + (last_digit** num_digits)
        
    print(sum)
    return True if sum == n else False

print(is_amstrong(n))