def eluids(x):
    hasil = []
    count = 0

    while x > 0:
        result = x % 2
        if result == 0:
            hasil.append("0")
        elif result == 1:
            hasil.append("1")
            count += 1
        x = x // 2

    print(count)
    hasil.reverse()
    return "".join(hasil)

print(eluids(59))

