# print name 5 times

n = 1
name = "Raaz"

def fn(n, name):
    print(name);
    
    if n == 5:
        return
    n+=1
    fn(n, name)


fn(n, name)