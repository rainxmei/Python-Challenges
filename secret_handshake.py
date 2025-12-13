def handshake(x):
    biner = ""
    while x > 0:
        if x % 2 == 0:
            biner = "0" + biner
        else:
            biner = "1" + biner
        x = x // 2
    return biner
    
def secret(x):
    hasil = []
    while len(x) != 5:
        x = "0" + x
        
    if x[-1] == "1":
        hasil.append("wink")
    if x[-2] == "1":
        hasil.append("double blink")
    if x[-3] == "1":
        hasil.append("close your eyes")
    if x[-4] == "1":
        hasil.append("jump")
    if x[-5] == "1":
        hasil.reverse()
    return hasil
    
print(secret(handshake(5)))