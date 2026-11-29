import tempfile
from pathlib import Path
from files_lab import read_matrix, selected_sum


def run_tests():
    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('2 3\n1 -2 3\n4 0 -6\n', encoding='utf-8')

        matrix = read_matrix(path)
        assert matrix == [[1, -2, 3], [4, 0, -6]]
        assert selected_sum(matrix) == 8

    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('1 1\n0\n', encoding='utf-8')
        assert read_matrix(path) == [[0]]

    try:
        read_matrix('non_existent_file_123.txt')
        assert False
    except FileNotFoundError:
        pass

    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('a b\n1 2\n', encoding='utf-8')
        try:
            read_matrix(path)
            assert False
        except ValueError:
            pass

    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('1 2\n1 x\n', encoding='utf-8')
        try:
            read_matrix(path)
            assert False
        except ValueError:
            pass

    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('2 2\n1 2\n', encoding='utf-8')
        try:
            read_matrix(path)
            assert False
        except ValueError:
            pass

    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'matrix.txt.txt'
        path.write_text('1 1\n5\nЛишняя строка\n', encoding='utf-8')
        try:
            read_matrix(path)
            assert False
        except ValueError:
            pass

    print('Все тесты пройдены успешно!')


if __name__ == '__main__':
    run_tests()