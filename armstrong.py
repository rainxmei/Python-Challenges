def armstrong(x):
    mylist = []
    y = str(x)
    for i in y:
        mylist.append(i)
    a = len(y)
    hasil = 0
    for j in mylist:
        hasil = hasil + (int(j)**a)
    print(hasil)
    
    if x != hasil:
        print("Bukan bilangan armstrong")
    else:
        print("Bilangan armstrong")
    
armstrong(153)