N = int(input("Введіть кількість елементів масиву: "))


arr = []
for i in range(N):
    num = int(input(f"Введіть елемент {i+1}: "))
    arr.append(num)


print("Додатні елементи масиву:")
for num in arr:
    if num > 0:
        print(num, end=" ")
