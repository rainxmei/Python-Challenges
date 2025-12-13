import math

def sort(x):
    mylist = [4, 8, 12, 16, 23, 28, 32]
    while len(mylist) > 1:
        a = math.floor(len(mylist) / 2)
        if mylist[a] == x:
            del mylist[:a]
        elif mylist[a] < x:
            del mylist[:(a+1)]
        elif mylist[a] >= x:
            del mylist[(a):]
    return mylist
    
print(sort(16))