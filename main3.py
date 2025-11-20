numbers = input("Введіть числа через пробіл: ").split()
numbers = list(map(int, numbers))

unique_numbers = list(set(numbers))

print("Список без дублікатів:", unique_numbers)
