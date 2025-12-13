def babilonia(number,presisi=0.000001):
    if number <= 0:
        return 0
    
    x = number/2
    while True:
        iterasi = 0
        iterasi += 1
        number2 = (x + number / x) / 2
        if abs(number2 - x) < presisi:
            break
        x = number2
        
        if iterasi >= 100:
            break
            
    return number2
    
    
    
print(babilonia(64))