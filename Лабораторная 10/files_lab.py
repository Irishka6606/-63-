def read_matrix(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except FileNotFoundError:
        raise FileNotFoundError(f'Файл не найден: {path}')
    except PermissionError:
        raise OSError(f'Нет прав на чтение файла: {path}')

    if not lines:
        raise ValueError('Файл пуст')

    header = lines[0].strip().split()
    if len(header) != 2:
        raise ValueError('Ошибка в строке 1: ожидалось два числа')

    try:
        rows = int(header[0])
        cols = int(header[1])
    except ValueError:
        raise ValueError('Ошибка в строке 1: строки и столбцы должны быть целыми числами')

    if rows <= 0 or cols <= 0:
        raise ValueError('Ошибка в строке 1: размеры должны быть положительными')

    if len(lines) < rows + 1:
        raise ValueError(f'Ошибка: не хватает строк данных. Ожидалось {rows}, получено {len(lines) - 1}')

    for i in range(rows + 1, len(lines)):
        if lines[i].strip():
            raise ValueError(f'Ошибка: лишние данные в строке {i + 1}')

    matrix = []
    for i in range(1, rows + 1):
        line = lines[i].strip()
        if not line:
            raise ValueError(f'Ошибка в строке {i + 1}: пустая строка')

        parts = line.split()
        if len(parts) != cols:
            raise ValueError(f'Ошибка в строке {i + 1}: ожидалось {cols} чисел, получено {len(parts)}')

        try:
            row = [int(x) for x in parts]
        except ValueError:
            raise ValueError(f'Ошибка в строке {i + 1}: все элементы должны быть целыми числами')

        matrix.append(row)

    return matrix

def selected_sum(matrix):
    total = 0
    for row in matrix:
        for val in row:
            if val > 0:
                total += val
    return total

