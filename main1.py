N = int(input("Введіть кількість елементів масиву: "))

arr = []
for i in range(N):
    arr.append(int(input(f"Елемент {i+1}: ")))

positive = [x for x in arr if x > 0]

if positive:
    print("Максимальний додатний елемент:", max(positive))
else:
    print("Додатних елементів немає.")
