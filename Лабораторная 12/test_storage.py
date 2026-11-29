import tempfile
from pathlib import Path
from storage import load_records, save_records

def run_storage_tests():
    with tempfile.TemporaryDirectory() as tmp_dir:
        path = Path(tmp_dir) / 'data.json'

        assert load_records(path) == []

        records = [{'id': 1, 'title': 'A', 'category': 'B', 'amount': 10, 'completed': True}]
        save_records(path, records)
        assert load_records(path) == records

        path.write_text('bad json', encoding='utf-8')
        try:
            load_records(path)
            assert False, 'Ошибка не обнаружена (поврежденный JSON)'
        except ValueError:
            pass

    print('Тесты storage.py пройдены!')

if __name__ == '__main__':
    run_storage_tests()