import math

n = 16

def isPrime(n):
    count = 0

    if n<= 0:
        return False

    limit = math.isqrt(n)

    for i in  range(1, limit + 1):
        if n % i == 0:
            count+=1

            if (n//i) != i:
                count+=1
    return True if count ==2 else False


print(isPrime(n))