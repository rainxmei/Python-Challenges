x = int(input("enter year: "))

if x % 4 == 0 and (x % 100 != 0 or x % 400 == 0):
    print(f"{x} tahun kabisat")
else:
    print(f"{x} bukan tahun kabisat")