def resistor(x,y,z):
    kode_warna = {
    "hitam" : 0,
    "cokelat" : 1,
    "merah" : 2,
    "orange" : 3,
    "kuning" : 4,
    "hijau" : 5,
    "biru" : 6,
    "ungu" : 7,
    "abu" : 8,
    "putih" : 9,
    }
    
    kode1 = kode_warna[x]
    kode2 = kode_warna[y]
    hasil = (kode1 * 10 + kode2) * (10**kode_warna[z])
    return hasil
    
print(resistor("merah", "cokelat" , "merah"))
    