mydict = {
    1: ['A', 'E', 'I', 'O', 'U', 'L', 'N', 'R', 'S', 'T'],
    2: ['D', 'G'],
    3: ['B', 'C', 'M', 'P'],
    4: ['F', 'H', 'V', 'W', 'Y'],
    5: ['K'],
    8: ['J', 'X'],
    10: ['Q', 'Z']
}

def scrable(x):
    hasil = 0
    x = x.upper()
    for i in x:
        for j,k in mydict.items():
            if i in k:
                hasil += j
                break
    return hasil

print(scrable("cabbage"))