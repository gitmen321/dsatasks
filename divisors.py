from math import sqrt
import math


n = 36


# O(n)

def print_divisors(n):
    divisor_num = []
    for i in range(1, n+1):
        divisor_num.append(i) if n % i == 0 else None
    return divisor_num

print(print_divisors(n))

def print_div(n):
    if n<=0:
        return []

    limit = math.isqrt(n)

    div_list = []

    for i in range(1, limit +1):
        if n % i ==0:
            div_list.append(i)

            if (n//i) != i:
                div_list.append(n//i)
    div_list.sort()

    return div_list

print(print_div(n))

