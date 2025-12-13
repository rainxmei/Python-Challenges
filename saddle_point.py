matrix = [
    [9,8,7,8],
    [5,3,2,4],
    [6,6,7,1]
]

def saddle(matrix):
    result = []
    max_rows = []
    min_column = []

    for row in matrix:
        max_rows.append(max(row))

    for j in range(len(matrix[0])):
        min_column.append(min(matrix[i][j] for i in range(len(matrix))))
    
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == max_rows[i] and matrix[i][j] == min_column[j]:
                result.append((i+1,j+1))

    print(max_rows)
    print(min_column)
    return result

print(saddle(matrix))



