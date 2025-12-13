def totalGandum():
        jumlah = 1
        hasil = 1
        for i in range(1,65):
            jumlah *= 2
            hasil = hasil + jumlah 
        return hasil

def kotakTertentu(x):
    if x > 64:
        raise ValueError("square must be between 1 and 64")
    else:
        jumlah = 1
        for i in range (1,x):
            jumlah *= 2
        return jumlah
        
print(totalGandum())
print(kotakTertentu(64))
    
    
