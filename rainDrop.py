def rainDrop(x):
    hasil = ""
    if x % 3 == 0:
        hasil = hasil + "pling "
    if x % 5 == 0:
        hasil = hasil + "plang "
    if x % 7 == 0:
        hasil = hasil + "plong "
    if x % 3 != 0 and x % 5 != 0 and x % 7 != 0:
        hasil = (str(x))
    return hasil
    
print(rainDrop(105))