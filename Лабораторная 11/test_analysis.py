from analysis import validate_todos, completion_counts, top_users, select_tasks


def run_tests():
    todos = [
        {'id': 1, 'userId': 5, 'title': 'task 1', 'completed': False},
        {'id': 2, 'userId': 5, 'title': 'task 2', 'completed': True},
        {'id': 3, 'userId': 10, 'title': 'task 3', 'completed': True},
        {'id': 4, 'userId': 10, 'title': 'task 4', 'completed': True},
        {'id': 5, 'userId': 5, 'title': 'task 5', 'completed': False}
    ]
    validate_todos(todos)

    counts = completion_counts(todos)
    assert counts == {5: 1, 10: 2}

    leaders = top_users(counts)
    assert leaders == [10]

    assert top_users({}) == []
    assert top_users({1: 0, 2: 0}) == []

    todos_leaders = [
        {'id': 1, 'userId': 1, 'title': 't', 'completed': True},
        {'id': 2, 'userId': 2, 'title': 't', 'completed': True},
    ]
    counts_l = completion_counts(todos_leaders)
    assert top_users(counts_l) == [1, 2]

    user_tasks = select_tasks(todos, 5)
    assert len(user_tasks) == 1
    assert user_tasks[0]['id'] == 2

    assert select_tasks(todos, 999) == []
    assert select_tasks([], 1) == []

    validate_todos([])

    error_cases = [
        ({'a': 1}, 'Объект вместо списка'),
        ([{'id': 1, 'userId': 1, 'title': 't'}], 'Отсутствует completed'),
        ([{'id': 1, 'userId': 1, 'title': 't', 'completed': 'false'}], 'completed строка'),
        ([{'id': True, 'userId': 1, 'title': 't', 'completed': True}], 'id = True (bool)'),
        ([{'id': 1, 'userId': 1, 'title': 't', 'completed': True},
          {'id': 1, 'userId': 2, 'title': 't2', 'completed': True}], 'Повторный id')
    ]

    for case_data, description in error_cases:
        try:
            validate_todos(case_data)
            assert False, f'Ошибка не обнаружена: {description}'
        except ValueError:
            pass

    print('Все тесты пройдены успешно!')


if __name__ == '__main__':
    run_tests()
