

cnt = 0

def print_counts(cnt):
    if cnt == 4:
        return 

    print(cnt, end="")
    
    print("")

    cnt += 1
    
    print_counts(cnt)
    

print(print_counts(cnt))