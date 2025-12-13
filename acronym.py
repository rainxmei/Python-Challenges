txt = "Liquid-crystal display"

def acronym(x):
    x = x.replace("-"," ")
    mylist = x.split()
    hasil = []

    for i in mylist:
        hasil.append(i[0])

    hasil = "".join(hasil)

    return hasil.upper()

print(acronym(txt))

