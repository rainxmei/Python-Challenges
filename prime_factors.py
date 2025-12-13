def faktor_prima(x):
    mylist = []
    a = x
    j = 2
    while j <= a:                    
        if x % j == 0:              
            mylist.append(j)
            x = x // j              
        else:
            j += 1                  
    return mylist

print(faktor_prima(60))