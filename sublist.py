l1 = []
l2 = [1,7,8]

def sublist(a,b):
    a = set(a)
    b = set(b)

    if a == b :
        return "a dan b sama"
    elif a.issubset(b):
        return "a sublist  b"
    elif a.issuperset(b):
        return "a superlist  b"
    else:
        return "a tidak sama dengan b"
    
print(sublist(l1,l2))