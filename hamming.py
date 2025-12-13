def hamming(x,y):
    if len(x) != len(y):
        raise ValueError("Strands must be of equal length.")
    else:
        count = 0
        for i in range(len(x)):
            if x[i] != y[i]:
                count += 1
        return count
            
teks1 = "GAGCCTACTAACGGGAT"
teks2 = "CATCGTAATGACGGCCT"

print(hamming(teks1,teks2))
                