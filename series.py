def series(lenght,slices):
    hasil = []
    for i in range(len(lenght)):
        if slices <= len(lenght):
            a = lenght[i:slices]
            slices += 1
            hasil.append(a)

    return " ".join(hasil)

print(series("49142",4))