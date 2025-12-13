mylist = [1, [2, 6, None], [[None, [4]], 5]]

def myarray(x):
    hasil = []
    for items in x:
        if isinstance(items, list):
            hasil.extend(myarray(items))
        elif items is not None:
            hasil.append(items)
    return hasil
    
print(myarray(mylist))
                