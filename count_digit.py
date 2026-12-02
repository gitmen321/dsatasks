

def extraction_digit(n):
    count = 0

    while n>0:
        # last_digit = n % 10
        count +=1
        n = n//10
    return count

print(extraction_digit(1))
