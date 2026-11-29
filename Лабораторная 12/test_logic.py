from logic import validate_records, add_record, find_records, set_completed, delete_record, statistics

def run_logic_tests():
    validate_records([])
    assert statistics([]) == {'total': 0, 'completed': 0, 'uncompleted': 0, 'total_amount': 0, 'categories': {}}

    records = []
    r1 = add_record(records, 'Python', 'Учеба', 4)
    r2 = add_record(records, 'Книга', 'Чтение', 2)
    assert r1['id'] == 1 and r2['id'] == 2
    validate_records(records)

    assert len(find_records(records, 'PY')) == 1
    assert len(find_records(records, 'python')) == 1

    set_completed(records, 2, True)
    stats = statistics(records)
    assert stats['total'] == 2
    assert stats['completed'] == 1
    assert stats['uncompleted'] == 1
    assert stats['total_amount'] == 6
    assert stats['categories'] == {'Учеба': 4, 'Чтение': 2}

    try:
        validate_records([{'id': 1, 'title': 't', 'category': 'c', 'amount': -1, 'completed': False}])
        assert False, 'Ошибка не обнаружена (amount=-1)'
    except ValueError:
        pass

    print('Тесты logic.py пройдены!')


if __name__ == '__main__':
    run_logic_tests()