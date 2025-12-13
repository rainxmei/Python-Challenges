import math 

def dart(x,y):
    jarak = math.sqrt(x**2 + y**2)
    if jarak <= 1 :
        print("poin 10")
    elif 5 >= jarak > 1:
        print("poin 5")
    elif 10 >= jarak > 5:
        print("poin 1")
    else:
        print("poin 0")
        
dart(0.8,0.2)
    
