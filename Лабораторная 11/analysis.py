import json

def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError('Корень JSON должен быть списком')

    seen_ids = set()
    for idx, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(f'Элемент {idx} должен быть словарем')

        if 'id' not in item:
            raise ValueError(f"В элементе {idx} отсутствует 'id'")
        if type(item['id']) is not int or item['id'] <= 0:
            raise ValueError(f"Поле 'id' в элементе {idx} должно быть положительным целым числом")
        if item['id'] in seen_ids:
            raise ValueError(f"Поле 'id' уникально, но встречается дубликат: {item['id']}")
        seen_ids.add(item['id'])

        if 'userId' not in item:
            raise ValueError(f"В элементе {idx} отсутствует 'userId'")
        if type(item['userId']) is not int or item['userId'] <= 0:
            raise ValueError(f"Поле 'userId' в элементе {idx} должно быть положительным целым числом")

        if 'title' not in item:
            raise ValueError(f"В элементе {idx} отсутствует 'title'")
        if not isinstance(item['title'], str) or not item['title'].strip():
            raise ValueError(f"Поле 'title' в элементе {idx} должно быть непустой строкой")

        if 'completed' not in item:
            raise ValueError(f"В элементе {idx} отсутствует 'completed'")
        if type(item['completed']) is not bool:
            raise ValueError(f"Поле 'completed' в элементе {idx} должно быть логическим (true/false)")

def completion_counts(todos):
    counts = {}
    for task in todos:
        user_id = task['userId']
        if user_id not in counts:
            counts[user_id] = 0
        if task['completed']:
            counts[user_id] += 1
    return counts

def top_users(counts):
    if not counts:
        return []

    max_completed = max(counts.values())
    if max_completed == 0:
        return []

    leaders = [user_id for user_id, count in counts.items() if count == max_completed]
    return sorted(leaders)

def select_tasks(todos, user_id, parameter=None):
    selected = []
    for task in todos:
        if task['userId'] == user_id and task['completed'] is True:
            selected.append(task)
    return selected