def collatz (x):
    if x == 0 or x < 0:
        raise ValueError("Only positive integers are allowed")
    else:
        print(f"{x}>", end="")
        while x != 1:
            if x % 2 == 0:
                x = x // 2
            else:
                x = (x * 3) + 1
            print(f"{x}>", end="")
            
collatz(3)
            