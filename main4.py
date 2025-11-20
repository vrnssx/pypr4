numbers = input("Введіть числа через пробіл: ").split()
numbers = list(map(int, numbers))

total = sum(numbers)

print("Сума елементів:", total)
