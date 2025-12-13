def anagram(x):
    y = "stone"
    while len(x) == len(y):
        for i in y:
            if i not in x:
                return "bukan anagram"
        return "anagram"
    return "bukan anagram"
print(anagram("toness"))