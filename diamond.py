huruf = "abcdefghijklmnopqrstuvwxyz"
#"e"
# x = 4
def diamond(n):
    mylist = []
    x = huruf.index(n)

    for baris in range(x * 2+1):
        jarak = abs(baris - x)
        index_huruf = x - jarak
        char = huruf[index_huruf]

        #432101234
        if x == jarak :
            tampilan = "." * jarak + char + "." * jarak
            mylist.append(tampilan)

        else:
            titik_tengah = ((x - jarak) * 2) - 1
            tampilan = "." * jarak + char + "." * titik_tengah + char + "." *jarak
            mylist.append(tampilan)

    return "\n".join(mylist)
    
print(diamond("e"))




