import string 

alfabet = string.ascii_lowercase
def pangram(x):
    a = "pangram"
    x = x.lower()
    for i in alfabet:
        if i not in x:
            a = "bukan pangram"
            return a
    return a
print (pangram("kbalhmrxtisvzounqgfwydecpj"))