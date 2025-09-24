N = 7


matrix = []

for i in range(N):
    row = []
    for j in range(N):
        row.append(N - i)
    matrix.append(row)


for row in matrix:
    for elem in row:
        print(elem, end=" ")
    print()
