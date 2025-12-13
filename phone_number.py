def number(x):
    hapus = str.maketrans("","","+()-_. ")
    return(x.translate(hapus))

print(number("+1 (613)-995-0253"))

