# print name 5 times


def print_name(i: int, n : int, name:str):
    if i>n:
        return
    print(name)
    
    print_name(i+1, n, name)
    

print_name(1, 5, "Raaz")