import sys
from pathlib import Path
import storage
import logic


def print_menu():
    print('\n--- МЕНЮ ---')
    print('1. Показать записи')
    print('2. Добавить запись')
    print('3. Найти записи')
    print('4. Изменить статус')
    print('5. Удалить запись')
    print('6. Показать статистику')
    print('7. Сохранить данные')
    print('8. Выйти')


def main():
    base_dir = Path(__file__).resolve().parent
    data_file = base_dir / 'data.json'

    try:
        records = storage.load_records(data_file)
        logic.validate_records(records)
        print(f'Загружено записей: {len(records)}')
        if not data_file.exists():
            print('Файл данных не найден. Начинаем с пустого списка')
    except (ValueError, OSError) as e:
        print(f'КРИТИЧЕСКАЯ ОШИБКА при загрузке: {e}')
        print('Завершение работы, чтобы не повредить файл')
        sys.exit(1)

    while True:
        print_menu()
        choice = input('Выберите действие (1-8): ').strip()

        if choice == '1':
            if not records:
                print('Нет записей.')
            else:
                for r in sorted(records, key=lambda x: x['id']):
                    status = 'Выполнено' if r['completed'] else 'Не выполнено'
                    print(f'[{r["id"]}] {r["title"]} | {r["category"]} | {r["amount"]} шт. | {status}')

        elif choice == '2':
            title = input('Название: ')
            category = input('Категория: ')
            while True:
                try:
                    amount_str = input('Количество (целое >= 0): ')
                    amount = int(amount_str)
                    if amount < 0:
                        print('Ошибка: количество не может быть отрицательным')
                        continue
                    break
                except ValueError:
                    print('Ошибка: введите целое число')

            try:
                new_rec = logic.add_record(records, title, category, amount)
                print(f'Запись добавлена. Присвоен ID: {new_rec["id"]}')
            except ValueError as e:
                print(f'Ошибка: {e}')

        elif choice == '3':
            query = input('Введите строку для поиска: ').strip()
            if not query:
                print('Поисковый запрос не может быть пустым')
                continue
            found = logic.find_records(records, query)
            if not found:
                print('Ничего не найдено')
            else:
                for r in found:
                    print(f'[{r["id"]}] {r["title"]} | {r["category"]}')

        elif choice == '4':
            try:
                r_id = int(input('Введите ID записи: '))
            except ValueError:
                print('ID должен быть числом')
                continue

            status_in = input('Установить статус (да/нет): ').strip().lower()
            if status_in not in ['да', 'нет']:
                print('Неверный ввод. Введите "да" или "нет"')
                continue

            completed = (status_in == 'да')
            if logic.set_completed(records, r_id, completed):
                print('Статус изменен')
            else:
                print(f'Запись с ID {r_id} не найдена')

        elif choice == '5':
            try:
                r_id = int(input('Введите ID для удаления: '))
            except ValueError:
                print('ID должен быть числом')
                continue

            confirm = input(f'Вы уверены, что хотите удалить запись {r_id}? (да/нет): ').strip().lower()
            if confirm == 'да':
                if logic.delete_record(records, r_id):
                    print('Запись удалена')
                else:
                    print('Запись не найдена')
            else:
                print('Удаление отменено')

        elif choice == '6':
            stats = logic.statistics(records)
            print(f'\nВсего записей: {stats["total"]}')
            print(f'Выполнено: {stats["completed"]}')
            print(f'Не выполнено: {stats["uncompleted"]}')
            print(f'Сумма amount по всем записям: {stats["total_amount"]}')
            print('Суммы по категориям:')
            if not stats['categories']:
                print('  (Нет категорий)')
            for cat, amt in stats['categories'].items():
                print(f'  {cat}: {amt}')

        elif choice == '7':
            try:
                storage.save_records(data_file, records)
                print('Данные успешно сохранены')
            except OSError as e:
                print(f'Ошибка сохранения: {e}')

        elif choice == '8':
            ans = input('Сохранить изменения перед выходом? (да/нет): ').strip().lower()
            if ans == 'да':
                try:
                    storage.save_records(data_file, records)
                    print('Данные сохранены. Выход')
                    break
                except OSError as e:
                    print(f'Ошибка сохранения: {e}. Программа останется открытой')
            elif ans == 'нет':
                print('Выход без сохранения')
                break
            else:
                print('Неверный ответ. Введите "да" или "нет"')
        else:
            print('Неверная команда. Выберите от 1 до 8')


if __name__ == '__main__':
    main()