import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, select_tasks

def main():
    base_dir = Path(__file__).resolve().parent
    input_file = base_dir / 'todos.json'
    leaders_file = base_dir / 'leaders.json'
    selected_file = base_dir / 'selected.json'

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        validate_todos(data)
        print('Данные успешно прочитаны и валидированы')

    except FileNotFoundError:
        print('Ошибка: Файл todos.json не найден')
        return
    except UnicodeDecodeError:
        print('Ошибка: Неверная кодировка файла')
        return
    except json.JSONDecodeError:
        print('Ошибка: Файл содержит некорректный JSON.')
        return
    except ValueError as e:
        print(f'Ошибка структуры данных: {e}')
        return
    except OSError as e:
        print(f'Ошибка доступа к файлу: {e}')
        return

    counts = completion_counts(data)
    leaders = top_users(counts)

    print(f'Количество выполненных задач: {counts}')
    print(f'Лидеры (топ пользователи): {leaders}')

    user_id = None
    while True:
        try:
            val = input('Введите положительный целый userId для выборки: ')
            user_id = int(val)
            if user_id <= 0:
                print('Ошибка: ID должно быть больше нуля')
                continue
            break
        except ValueError:
            print('Ошибка: введено не целое число')

    selected = select_tasks(data, user_id)
    print(f'Задач для пользователя {user_id}: {len(selected)}')

    try:
        leaders_tasks_ids = [task['id'] for task in data if task['userId'] in leaders]
        with open(leaders_file, 'w', encoding='utf-8') as f:
            json.dump(leaders_tasks_ids, f, ensure_ascii=False, indent=2)

        with open(selected_file, 'w', encoding='utf-8') as f:
            json.dump(selected, f, ensure_ascii=False, indent=2)

        print(f'Результаты сохранены в {leaders_file.name} и {selected_file.name}')

    except OSError as e:
        print(f'Ошибка при сохранении файлов: {e}')

if __name__ == '__main__':
    main()