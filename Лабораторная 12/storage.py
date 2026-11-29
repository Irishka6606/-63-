import json
from pathlib import Path

def load_records(path):
    p = Path(path)
    if not p.exists():
        return []

    try:
        with open(p, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except json.JSONDecodeError:
        raise ValueError('Файл поврежден или содержит некорректный JSON.')
    except UnicodeDecodeError:
        raise ValueError('Файл имеет неверную кодировку (ожидается UTF-8).')
    except OSError as e:
        raise OSError(f'Ошибка доступа к файлу: {e}')

def save_records(path, records):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
    except OSError as e:
        raise OSError(f'Не удалось сохранить файл: {e}')