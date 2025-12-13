hh = 10000000000000

def gigsec(x):
    mylist = []
    count = 0
    myin = str(hh)
    re = myin[::-1]
    for i in re:
        if count % 3 == 0 and count != 0:
            mylist.append("_")
        mylist.append(i)
        count += 1
    mylist.reverse()
    result = "".join(mylist)
    return result
        
print(gigsec(hh))
        