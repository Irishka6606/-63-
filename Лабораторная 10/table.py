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