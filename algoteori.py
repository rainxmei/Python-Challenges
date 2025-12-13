def konversi(val,bilangan):
    i = 0
    desimal = 0
    for char in val:
        if char in "0123456789":
            char = int(char)
        elif char in "Aa":
            char = 10
        elif char in "Bb":
            char = 11
        elif char in "Cc":
            char = 12
        elif char in "Dd":
            char = 13
        elif char in "Ee":
            char = 14
        elif char in "Ff":
            char = 15

        pangkat = len(val) - 1 - i
        desimal += char * bilangan**pangkat
        i += 1
    return desimal 

def konversi2(val,bilangan):
    hasil = []
    while val > 0:
        jumlah = val % bilangan
        if jumlah < 10:
            jumlah = str(jumlah)
        elif jumlah == 10:
            jumlah = "A"
        elif jumlah == 11:
            jumlah = "B"
        elif jumlah == 12:
            jumlah = "C"
        elif jumlah == 13:
            jumlah = "D"
        elif jumlah == 14:
            jumlah = "E"
        elif jumlah == 15:
            jumlah = "F"

        hasil.append(jumlah)
            
        val = val // bilangan
    hasil.reverse()
    return "".join(hasil)


print(konversi("110011", 2))
print(konversi2(439,16))