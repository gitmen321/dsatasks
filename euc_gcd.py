

def find_euc_gcd(a, b):

    gcd = 1

    while a > 0 and b > 0:

        if a > b :
            a = a % b
        else:
            b = b % a

        if a == 0:
            gcd = b
        else:
            gcd = a
    return gcd

print(find_euc_gcd(55, 10))