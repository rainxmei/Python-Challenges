def isogram(x):
    if len(x) != len(set(x)):
        print("bukan isogram")
    else:
        print("isogram")
    
isogram("isogram")