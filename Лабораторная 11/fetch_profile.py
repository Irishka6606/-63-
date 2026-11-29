import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

def fetch_profile(login):
    if not login.strip():
        raise ValueError('Логин не может быть пустым')

    url = f'https://api.github.com/users/{quote(login)}'

    request = Request(url, headers={
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'python-course-app'
    })

    try:
        with urlopen(request, timeout=5) as response:
            data = json.loads(response.read().decode('utf-8'))
            if not isinstance(data, dict):
                raise ValueError('Ответ от сервера не является объектом JSON')
            return data
    except HTTPError as e:
        raise ValueError(f'Сервер вернул HTTP ошибку: {e.code} {e.reason}')
    except (URLError, socket.timeout) as e:
        raise ConnectionError(f'Не удалось получить данные из сети: {e}')
    except json.JSONDecodeError:
        raise ValueError('Сервер вернул некорректный JSON')

def main():
    print('--- Загрузка профиля GitHub ---')
    login = input('Введите логин GitHub: ').strip()

    base_dir = Path(__file__).resolve().parent
    output_file = base_dir / 'profile.json'

    if not login:
        sample_file = base_dir / 'profile_sample.json'
        try:
            with open(sample_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print('Использованы учебные локальные данные')
        except FileNotFoundError:
            print('Ошибка: Локальный файл profile_sample.json не найден')
            return
    else:
        try:
            data = fetch_profile(login)
            print('Данные успешно загружены с GitHub')
        except (ValueError, ConnectionError) as e:
            print(f'Ошибка: {e}')
            return

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f'Профиль сохранён в {output_file.name}')

        print(f'Login: {data.get('login')}')

    except OSError as e:
        print(f'Ошибка записи файла: {e}')

if __name__ == '__main__':
    main()