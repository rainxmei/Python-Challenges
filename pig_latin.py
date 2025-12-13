vokal = {"a","i","u","e","o"}
vokal_y = {"a","i","u","e","o","y"}
spesial = {"xr","yt"}

def translate(x):
    hasil = []
    for word in x.split():
        if word[0] in vokal or word[:2] in spesial:
            hasil.append(word + "ay")
            continue
        for i in range(1,len(word)):
            if word[i] in vokal_y:
                if word[i] == "u" and word[i-1] == "q":
                    i += 1
                hasil.append(word[i:] + word[:i] + "ay")
                break
    return " ".join(hasil)
    
print(translate("quick"))
    

            
