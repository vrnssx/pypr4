size = 7
matrix = []

for i in range(size):
    row = []
    for j in range(size):
        if j < size - i:
            row.append(j + 1 + i)
        else:
            row.append(0)
    matrix.append(row)

for row in matrix:
    print(row)
