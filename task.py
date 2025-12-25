def process_matrix(matrix):
    negatives = []

    for i in range(5):
        for j in range(6):
            if matrix[i][j] < 0:
                negatives.append((i, j))

    k = len(negatives)

    if k % 2 == 0:
        for idx in range(k // 2):
            i, j = negatives[idx]
            matrix[i][j] = 0
    else:
        for i, j in negatives:
            matrix[i][j] = k

    return matrix


def main():
    matrix = []

    print("Введіть матрицю 5x6:")
    for _ in range(5):
        row = list(map(int, input().split()))
        matrix.append(row)

    result = process_matrix(matrix)

    print("Результат:")
    for row in result:
        print(row)


main()
