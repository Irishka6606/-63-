import sys
from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

def read_positive_integer(prompt):
    while True:
        try:
            val = input(prompt)
            number = int(val)
        except ValueError:
            print('Ошибка: введено не целое число')
            continue

        if number > 0:
            return number
        else:
            print('Ошибка: число должно быть больше нуля')

def main():
    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / 'matrix.txt'
    report_path = base_dir / 'report.txt'

    print('--- Проверка надежного ввода ---')
    size = read_positive_integer('Введите положительное целое число: ')
    print(f'Принято число: {size}\n')

    print('--- Чтение и обработка матрицы ---')
    try:
        matrix = read_matrix(input_path)
        r_sums = row_sums(matrix)
        c_sums = column_sums(matrix)
        variant_sum = selected_sum(matrix)

        report_content = (
            f'Суммы строк: {' '.join(map(str, r_sums))}\n'
            f'Суммы столбцов: {' '.join(map(str, c_sums))}\n'
            f'Результат варианта: {variant_sum}\n'
        )

        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f'Успешно! Отчет сохранен в {report_path.name}')
        print('Содержимое отчета:')
        print(report_content.strip())

    except FileNotFoundError as e:
        print(f'Ошибка: {e}')
        print('Отчет не был изменен.')
    except ValueError as e:
        print(f'Ошибка формата: {e}')
        print('Отчет не был изменен.')
    except OSError as e:
        print(f'Ошибка доступа к файлу: {e}')
        print('Отчет не был изменен.')
    except Exception as e:
        print(f'Неизвестная ошибка: {e}')


if __name__ == '__main__':
    main()

