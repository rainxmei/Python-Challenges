numbers = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
romans = ["M", "CM", "D","CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

def roman(x):
    hasil = []

    while x > 0:
        for i in numbers:
            if x >= i:
                index = numbers.index(i)
                hasil.append(romans[index])
                x -= i
    return "".join(hasil)

print(roman(9))