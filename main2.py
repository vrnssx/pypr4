rows = int(input("Кількість рядків: "))
cols = int(input("Кількість стовпців: "))

matrix = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input(f"Елемент [{i}][{j}]: ")))
    matrix.append(row)

print("\nОтримана матриця:")
for row in matrix:
    print(row)
