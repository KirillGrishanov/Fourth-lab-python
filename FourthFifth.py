def generate_squares():
    n = int(input("Введіть кількість елементів у множині: "))
    squares = []
    for i in range(1, 1001):
        squares.append(i * i)

    if n > len(squares):
        n = len(squares)

    result = squares[:n]

    print("{" + ", ".join(str(x) for x in result) + "}")

generate_squares()
