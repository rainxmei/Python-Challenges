plain  = "abcdefghijklmnopqrstuvwxyz"
cipher = "zyxwvutsrqponmlkjihgfedcba"
x = "a"

def atbash(x):
    x = x.lower()
    hasil = ""

    for char in x:
        count = 0
        for i in plain:
            if char == i:
                hasil += str(cipher[count])
            count += 1
    return hasil

print(atbash("gvhg"))
            

        