myin = "AUGUUUUAAUCU"

def protein(x):
    mylist = []
    hasil = []
    for i in range(0,len(x),3):
        mylist.append(myin[i:i+3])
    for val in mylist:
        if val in ["UAA", "UAG", "UGA"]:
            break
        elif val == "AUG":
            hasil.append("Methionine")
        elif val in ["UUU", "UUC"]:
            hasil.append("Phenylalanine")
        elif val in ["UCU", "UCC", "UCA", "UCG"]:
            hasil.append("Serine")
        elif val in ["UAU", "UAC"]:
            hasil.append("Tyrosine")
        elif val in ["UGU", "UGC"]:
            hasil.append("Cysteine")
        elif val in ["UGG"]:
            hasil.append("Tryptophan")
                   
    return hasil

print(protein(myin))