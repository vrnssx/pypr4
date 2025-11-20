numbers = input("Введіть числа через пробіл: ").split()
numbers = list(map(int, numbers))

unique_set = set(numbers)
duplicates = {x for x in numbers if numbers.count(x) > 1}

print("Множина (унікальні значення):", unique_set)
print("Елементи, які повторюються:", duplicates)