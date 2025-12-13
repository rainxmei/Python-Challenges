def prime(n):
    mylist = [2]
    x = 3
    y = 2

    while len(mylist) < n:
        for j in range(2,x):
            if x % j == 0:
                break
            if j == (x - 1):
                mylist.append(x)
        x += 1
    return ",".join(map(str,mylist))

print(prime(3))

        