def rna(dna):
    hasil =""
    for i in dna:
        if i == "G":
            i = "C"
        elif i == "C":
            i = "G"
        elif i == "T":
            i = "A"
        elif i == "A":
            i = "U"
            
        hasil = hasil + i
    return hasil        

print(rna("GCTA"))