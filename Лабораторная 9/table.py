def row_sums(matrix):
    if not matrix:
        return []
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []

    cols_count = len(matrix[0])
    sums = []

    for col in range(cols_count):
        current_sum = 0
        for row in range(len(matrix)):
            current_sum += matrix[row][col]
        sums.append(current_sum)

    return sums


def diagonal_pattern(size):
    if size < 1:
        return []

    result = []
    for row in range(size):
        new_row = []
        for col in range(size):
            if row == col:
                new_row.append(0)
            elif row < col:
                new_row.append(1)
            else:
                new_row.append(2)
        result.append(new_row)

    return result


def transform(matrix):
    if not matrix:
        return []

    new_matrix = []
    for row in matrix:
        new_row = []
        for val in row:
            if val < 0:
                new_row.append(0)
            else:
                new_row.append(val)
        new_matrix.append(new_row)

    return new_matrix

