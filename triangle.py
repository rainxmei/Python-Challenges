a = input("masukkan panjang sisi pertama: ")
b = input("masukkan panjang sisi kedua: ")
c = input("masukkan panjang sisi ketiga: ")

if a + b <= c or a + c <= b or b + c <= a:
    print("bukan segitiga")   
else:
    if a == b and b == c:
        print("segitiga sama sisi")
    elif a == b or a == c or b == c:
        print("segitiga sama kaki")
    else:
        print("segitiga sembarang")