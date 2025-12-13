def multi(limit,value):
    multiple = set()
    for i in value:
        if i > 0:
            for j in range(i,limit,i):
                multiple.add(j)
    multiples = sum(multiple)
    return multiples
    
print(multi(20,[3,5]))