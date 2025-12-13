def squares(x):
    hasil1 = 0
    hasil2 = 0
    for i in range(1,(x+1)):
        hasil1 += i
    hasil1 = hasil1**2
    
    for i in range(1,(x+1)):
        hasil2 += i**2
    
    final = hasil1 - hasil2
    return final
    
print(squares(10))