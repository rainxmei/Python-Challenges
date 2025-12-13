def isbn(x):
    hasil = 0
    a = 10
    x = x.replace("-", "")
    for i in x:
        hasil += int(i) * (a)
        a -= 1
    final = hasil % 11
    
    if  final == 0:
        print("valid")
    else:
        print("tidak valid")
    
isbn("3-598-21508-8")