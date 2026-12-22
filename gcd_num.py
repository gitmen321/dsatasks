


def find_gcd(n1, n2):

    gcd = 1

    for i in range(1, min(n1, n2)+1):
        if n1 % i == 0 and n2% i  == 0:
            gcd = i
    return gcd


# efficient complexity

def find_gcd2(n1, n2):
    gcd = 1

    for i in range(min(n1, n2), 0, -1):
        if n1 % i == 0 and n2 % i ==0:
            gcd = i
            return gcd


print(find_gcd(20, 40))
print(find_gcd2(20,40))


