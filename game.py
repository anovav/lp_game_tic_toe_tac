def ttc(number: int) -> list:
    matrix = ["_"] * number
    for i in range(0, len(matrix), 3):
        print(' '.join(matrix[i:i + 3]))

    while True:
        while True:
            gamer_1 = int(input("Игрок X Введите номер клетки: "))
            if matrix[gamer_1 - 1] == "_":
                matrix[gamer_1 - 1] = "X"
                break
            else:
                print("Клетка занята. Введите номер пустой клетки")

        # print(matrix)
        for i in range(0, len(matrix), 3):
            print(' '.join(matrix[i:i + 3]))
        if check_win(matrix):
            print("Игрок X победил")
            break

        if "_" not in matrix:
            print("Ничья")
            break

        while True:
            gamer_2 = int(input("Игрок O Введите номер клетки: "))
            if matrix[gamer_2 - 1] == "_":
                matrix[gamer_2 - 1] = "O"
                break
            else:
                print("Клетка занята. Введите номер пустой клетки")
        # print(matrix)
        for i in range(0, len(matrix), 3):
            print(' '.join(matrix[i:i + 3]))
        if check_win(matrix):
            print("Игрок O победил")
            break

        if "_" not in matrix:
            print("Ничья")
            break

    for i in range(0, len(matrix), 3):
        print(' '.join(matrix[i:i + 3]))
    return matrix


def check_win(matrix):
    win_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]
    for combination in win_combinations:
        a, b, c = combination
        if matrix[a] == matrix[b] == matrix[c] and matrix[a] != "_":
            return True

    return False


ttc(9)
