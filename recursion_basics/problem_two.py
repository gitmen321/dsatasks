# print 1 to N times

def print_numbers(i:int, n:int):
    if i > n:
        return
    
    print(i)
    
    print_numbers(i+1, n)

print_numbers(1, 4)
