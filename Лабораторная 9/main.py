from table import row_sums, column_sums, diagonal_pattern, transform
def input_matrix():
    rows = int(input('Количество строк: '))
    columns = int(input('Количество столбцов: '))
    matrix = []

    for i in range(rows):
        row = [int(part) for part in input(f'Введите {columns} чисел для строки {i + 1} через пробел: ').split()]

        while len(row) != columns:
            print(f'Нужно ровно {columns} чисел. Попробуйте снова')
            row = [int(part) for part in input(f'Введите {columns} чисел для строки {i + 1}: ').split()]

        matrix.append(row)
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    print('--- Ввод прямоугольной матрицы ---')
    matrix = input_matrix()

    print('\nИсходная матрица:')
    print_matrix(matrix)

    print('\nСуммы строк:')
    print(row_sums(matrix))

    print('Суммы столбцов:')
    print(column_sums(matrix))

    print('\n--- Диагональный узор ---')
    size = int(input('Введите положительный размер для узора: '))
    while size < 1:
        size = int(input('Размер должен быть >= 1. Введите снова: '))

    pattern = diagonal_pattern(size)
    print(f'Узор размера {size}:')
    print_matrix(pattern)

    print('\n--- Индивидуальный вариант (преобразование) ---')
    new_matrix = transform(matrix)
    print('Новая (преобразованная) таблица:')
    print_matrix(new_matrix)

    print('\nИсходная матрица после преобразования (должна остаться прежней):')
    print_matrix(matrix)


if __name__ == '__main__':
    main()
