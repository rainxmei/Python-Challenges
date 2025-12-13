def bob (x):
    if x[-1] == "?" and x != x.upper():
        print("tentu.")
    elif x == x.upper() and x[-1] != "?" and not x.isspace():
        print("Wah, santai aja!")
    elif x == x.upper() and x[-1] == "?":
        print("Tenang saja, aku tahu apa yang kulakukan!")
    elif not x or x.isspace():
        print("Baiklah. Jadilah seperti itu!")
    else:
        print("Apapun.")

bob("fdf")
        