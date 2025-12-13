def perfect(x):
    mylist = []
    for i in range(1,x):
        if x % i == 0:
            mylist.append(i)
            
    a = sum(mylist)
    print(mylist)
    print(a)
    if x == a:
        print("sempurna")
    elif x < a:
        print("melimpah")
    else:
        print("kurang")
    
perfect(12)
    