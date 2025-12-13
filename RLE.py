txt = "12A7B"
zz = "AAAAAAAAAAAABBBBBBB"

def decode(x):
    digit = ""
    hasil = ""

    for i in range(len(x)):
        if x[i].isdigit():
            digit += x[i]
        else:
            if digit == "":
                hasil += x[i]
            else: 
                z = int(digit)
                for j in range(z):
                    hasil += x[i]
            digit = ""
    return hasil

def encode(x):
    hasil = ""
    char = ""
    tmp = ""
    
    for i in range(len(x)):
        if tmp == "":
            tmp = x[i]
            char += x[i]
        else:
            if x[i] == tmp:
                char += x[i]
            else:
                hasil += (str(len(char)) + str(tmp))
                tmp = x[i]
                char = x[i]
    if char:
        hasil += (str(len(char)) + str(tmp))
    
    return hasil

print(decode(txt))
print(encode(zz))
