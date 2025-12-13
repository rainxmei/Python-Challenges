matrix = [
    ["A","B","C"],
    ["D","E","F"]
]

for row in matrix:
    for val in row:
        print(val, end=' ')
    print()

def transpose_matrix(x):
    transpose = []

    for i in range(len(matrix[0])):
        new_row = []
        for j in range(len(matrix)):
            new_row.append(matrix[j][i])
        transpose.append(new_row)

    for row in transpose:
        for val in row:
            print(val, end=" ")
        print()
    return 

transpose_matrix(matrix)