val = "4539 3195 0343 6467"

def luhn(x):
    hasil = []  
    count = 1
    x = x.replace(" ","")

    for i in range(len(x)-1,-1,-1):
        if count % 2 == 0:
            a = int(x[i]) * 2
            if a > 9:
                a -= 9
            hasil.append(a)
        else:
            hasil.append(int(x[i]))
        count += 1

    akhir = sum(hasil)

    if akhir % 10 == 0:
        return "Valid"
    else:
        return "Tidak Valid"

print(luhn(val))