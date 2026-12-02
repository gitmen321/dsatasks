n = 54321

def revers_num(n):
    reverse = 0

    while n>0:
        last_digit = n % 10
        n = n //10

        reverse = (reverse * 10) + last_digit
    return reverse

print(revers_num(n)) 