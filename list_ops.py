def append(list1,list2):
    hasil = list1 + list2
    return hasil
    
def concatenate(x):
    mylist = []
    for i in x:
        mylist += i
    return mylist
    
def filter(x):
    kalimat = "hello world"
    if x in kalimat:
        return True
    else:
        return False
        
def length(x):
    i = 0
    for a in x:
        i += 1
    return i
    
def map(x):
    for i in x:
        hasil += myfunc(i)
    myfunc = lambda a: a * 2
    return hasil

def foldl(x):
    hasil = x[0]
    for i in x[1:]:
        hasil -= i
    return hasil
    
def foldr(x):
    hasil = x[-1]
    for i in x[-2::-1]:
        hasil -= i
    return hasil
    
print(append([1,1,3],[2,]))
print(concatenate("banana"))
print(filter("hello"))
print(length("banana"))
print(foldl([1, 1, 3, 2]))
print(foldr([1, 1, 3, 2]))