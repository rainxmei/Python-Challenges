def twofer(nama = " "):
    if nama == " ":
        return f"one for you, one for me"
    return f"one for {nama}, one for me"
print(twofer("aaa"))