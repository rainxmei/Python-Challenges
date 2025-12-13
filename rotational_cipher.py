def rot(x,y):
    hasil = ""
    for i in x:
        geser = ((ord(i) - 97 + y) % 26 + 97)
        a = chr(geser)
        hasil = hasil + a
    return hasil
        
print(rot("abc", 25))