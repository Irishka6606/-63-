from table import row_sums, column_sums, diagonal_pattern, transform

def run_tests():
    m1 = [[1, 2, 3], [4, 5, 6]]
    assert row_sums(m1) == [6, 15], 'Ошибка в row_sums для 2x3'
    assert column_sums(m1) == [5, 7, 9], 'Ошибка в column_sums для 2x3'

    m2 = [[7]]
    assert row_sums(m2) == [7], 'Ошибка в row_sums для 1x1'
    assert column_sums(m2) == [7], 'Ошибка в column_sums для 1x1'
    assert diagonal_pattern(1) == [[0]], 'Ошибка в diagonal_pattern для размера 1'

    m3 = [[1], [-1], [0]]
    assert row_sums(m3) == [1, -1, 0], 'Ошибка в row_sums для столбца'
    assert column_sums(m3) == [0], 'Ошибка в column_sums для столбца'

    empty_m = []
    assert row_sums(empty_m) == [], 'Ошибка row_sums для пустой матрицы'
    assert column_sums(empty_m) == [], 'Ошибка column_sums для пустой матрицы'
    assert transform(empty_m) == [], 'Ошибка transform для пустой матрицы'

    expected_pattern = [
        [0, 1, 1],
        [2, 0, 1],
        [2, 2, 0]
    ]
    assert diagonal_pattern(3) == expected_pattern, 'Ошибка в диагональном узоре'

    control_matrix = [[-2, 0, 3], [4, -5, 6]]
    expected_transform = [[0, 0, 3], [4, 0, 6]]
    assert transform(control_matrix) == expected_transform, 'Ошибка в transform'

    result_matrix = transform(control_matrix)
    result_matrix[0][0] = 999
    assert control_matrix[0][0] == -2, 'Ошибка! Функция transform изменила исходную матрицу'

    print('Все тесты пройдены успешно!')

if __name__ == '__main__':
    run_tests()

